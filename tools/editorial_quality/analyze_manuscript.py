#!/usr/bin/env python3
"""Deterministic editorial signals for Markdown manuscripts.

This tool counts and compares textual patterns. It does not infer author identity,
reader emotion, clinical meaning, originality, or editorial quality. Those remain
semantic/human review tasks.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import statistics
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable


VERSION = "1.0.1"
SCHEMA_VERSION = "editorial-quality-signals/1.0"
WORD_RE = re.compile(r"[^\W_]+(?:['’][^\W_]+)*", re.UNICODE)
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
URL_RE = re.compile(r"https?://[^\s)>\]]+")


@dataclass(frozen=True)
class Block:
    kind: str
    text: str
    heading_path: tuple[str, ...]
    line: int
    chapter: str


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def normalize(text: str) -> str:
    return " ".join(token.lower().replace("’", "'") for token in WORD_RE.findall(text))


def words(text: str) -> list[str]:
    return [token.lower().replace("’", "'") for token in WORD_RE.findall(text)]


def percentile(values: list[int], fraction: float) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    pos = (len(ordered) - 1) * fraction
    low = math.floor(pos)
    high = math.ceil(pos)
    if low == high:
        return float(ordered[low])
    return ordered[low] + (ordered[high] - ordered[low]) * (pos - low)


def distribution(values: list[int]) -> dict[str, float | int]:
    if not values:
        return {"count": 0, "min": 0, "mean": 0, "median": 0, "p90": 0, "max": 0, "stdev": 0}
    return {
        "count": len(values),
        "min": min(values),
        "mean": round(statistics.fmean(values), 2),
        "median": round(statistics.median(values), 2),
        "p90": round(percentile(values, 0.90), 2),
        "max": max(values),
        "stdev": round(statistics.pstdev(values), 2),
    }


def matches_any(value: str, patterns: Iterable[str]) -> bool:
    return any(re.search(pattern, value, flags=re.IGNORECASE) for pattern in patterns)


def classify(heading_path: tuple[str, ...], text: str, config: dict[str, Any]) -> str:
    path = " / ".join(heading_path)
    if text.lstrip().startswith("|") and "|" in text.strip("|"):
        return "table"
    heading_patterns = config["classification"]["heading_patterns"]
    priority = config["classification"].get("priority", list(heading_patterns))
    for label in priority:
        patterns = heading_patterns.get(label, [])
        if matches_any(path, patterns):
            return label
    return "narrative"


def parse_markdown(text: str, config: dict[str, Any]) -> tuple[list[Block], list[dict[str, Any]]]:
    blocks: list[Block] = []
    headings: list[dict[str, Any]] = []
    path: list[str] = []
    chapter = "Front matter"
    paragraph: list[str] = []
    paragraph_line = 1

    def flush() -> None:
        nonlocal paragraph
        if paragraph:
            joined = " ".join(part.strip() for part in paragraph).strip()
            if joined:
                blocks.append(Block(classify(tuple(path), joined, config), joined, tuple(path), paragraph_line, chapter))
            paragraph = []

    for line_no, raw in enumerate(text.splitlines(), start=1):
        heading = HEADING_RE.match(raw)
        if heading:
            flush()
            level = len(heading.group(1))
            title = heading.group(2).strip()
            path[:] = path[: level - 1]
            path.append(title)
            unit_patterns = config["analysis"].get("unit_heading_patterns", [r"^Chapter\s+\d+\b", r"^Introduction$", r"^Conclusion$"])
            if matches_any(title, unit_patterns):
                chapter = title
            headings.append({"level": level, "title": title, "line": line_no, "chapter": chapter})
        elif not raw.strip():
            flush()
        else:
            if not paragraph:
                paragraph_line = line_no
            paragraph.append(raw)
    flush()
    return blocks, headings


def sentence_split(text: str) -> list[str]:
    compact = re.sub(r"\s+", " ", text.strip())
    if not compact:
        return []
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+(?=[A-ZÁÉÍÓÚÜÑ0-9“\"])", compact) if part.strip()]


def count_syllables_en(word: str) -> int:
    cleaned = re.sub(r"[^a-z]", "", word.lower())
    if not cleaned:
        return 0
    groups = re.findall(r"[aeiouy]+", cleaned)
    count = len(groups)
    if cleaned.endswith("e") and not cleaned.endswith(("le", "ye")) and count > 1:
        count -= 1
    return max(1, count)


def count_syllables_es(word: str) -> int:
    cleaned = re.sub(r"[^a-záéíóúü]", "", word.lower())
    if not cleaned:
        return 0
    return max(1, len(re.findall(r"[aeiouáéíóúü]+", cleaned)))


def readability(tokens: list[str], sentences: list[str], language: str) -> dict[str, Any]:
    if not tokens or not sentences:
        return {"indicator": "unavailable", "score": None, "limitation": "Insufficient words or sentences."}
    if language.startswith("es"):
        syllables = sum(count_syllables_es(token) for token in tokens)
        score = 206.84 - 0.60 * (syllables * 100 / len(tokens)) - 1.02 * (len(sentences) * 100 / len(tokens))
        name = "Fernandez-Huerta approximation"
    else:
        syllables = sum(count_syllables_en(token) for token in tokens)
        score = 206.835 - 1.015 * (len(tokens) / len(sentences)) - 84.6 * (syllables / len(tokens))
        name = "Flesch Reading Ease approximation"
    return {
        "indicator": name,
        "score": round(score, 2),
        "limitation": "Heuristic syllable counts; use for within-language comparison, not a universal quality grade.",
    }


def msttr(tokens: list[str], window: int = 100) -> float:
    if not tokens:
        return 0.0
    if len(tokens) < window:
        return len(set(tokens)) / len(tokens)
    chunks = [tokens[i : i + window] for i in range(0, len(tokens) - window + 1, window)]
    return statistics.fmean(len(set(chunk)) / len(chunk) for chunk in chunks)


def phrase_count(normalized_text: str, phrase: str) -> int:
    target = normalize(phrase)
    if not target:
        return 0
    return len(re.findall(r"(?<!\w)" + re.escape(target) + r"(?!\w)", normalized_text))


def term_metrics(blocks: list[Block], config: dict[str, Any]) -> list[dict[str, Any]]:
    included = set(config["analysis"]["term_content_types"])
    eligible = [block for block in blocks if block.kind in included]
    total_words = sum(len(words(block.text)) for block in eligible)
    by_chapter: dict[str, list[str]] = defaultdict(list)
    for block in eligible:
        by_chapter[block.chapter].append(block.text)
    full = normalize(" ".join(block.text for block in eligible))
    results = []
    for rule in config.get("tracked_terms", []):
        term = rule["term"]
        match_terms = rule.get("matches", [term])
        count = sum(phrase_count(full, match_term) for match_term in match_terms)
        per_1k = count * 1000 / total_words if total_words else 0
        chapter_counts = {
            chapter: sum(phrase_count(normalize(" ".join(parts)), match_term) for match_term in match_terms)
            for chapter, parts in sorted(by_chapter.items())
        }
        chapter_counts = {key: value for key, value in chapter_counts.items() if value}
        results.append(
            {
                "term": term,
                "matches": match_terms,
                "count": count,
                "per_1000_words": round(per_1k, 3),
                "max_per_1000": rule.get("max_per_1000"),
                "chapters": chapter_counts,
                "status": "signal" if rule.get("max_per_1000") is not None and per_1k > rule["max_per_1000"] else "within_profile",
                "note": rule.get("note", ""),
            }
        )
    return results


def repeated_ngrams(blocks: list[Block], config: dict[str, Any]) -> list[dict[str, Any]]:
    output: list[dict[str, Any]] = []
    allowed = {normalize(item) for item in config["analysis"].get("allowed_repeated_phrases", [])}
    stop = set(config["analysis"].get("ngram_stopwords", []))
    sequences: list[list[str]] = []
    for block in blocks:
        normalized = normalize(block.text)
        for phrase in sorted(allowed, key=len, reverse=True):
            normalized = re.sub(r"(?<!\w)" + re.escape(phrase) + r"(?!\w)", "\n", normalized)
        sequences.extend(words(segment) for segment in normalized.splitlines() if words(segment))
    for size in config["thresholds"]["ngram_sizes"]:
        counts: Counter[str] = Counter()
        for tokens in sequences:
            counts.update(" ".join(tokens[i : i + size]) for i in range(len(tokens) - size + 1))
        for phrase, count in counts.items():
            parts = phrase.split()
            if count < config["thresholds"]["ngram_min_count"] or phrase in allowed:
                continue
            if sum(part not in stop for part in parts) < config["thresholds"]["ngram_min_content_words"]:
                continue
            output.append({"ngram": phrase, "size": size, "count": count})
    return sorted(output, key=lambda item: (-item["count"], -item["size"], item["ngram"]))[: config["thresholds"]["ngram_report_limit"]]


def similar_paragraphs(blocks: list[Block], config: dict[str, Any]) -> list[dict[str, Any]]:
    eligible = []
    min_words = config["thresholds"]["similarity_min_words"]
    included = set(config["analysis"]["primary_content_types"])
    for block in blocks:
        if block.kind not in included:
            continue
        token_set = set(words(block.text))
        if len(words(block.text)) >= min_words:
            eligible.append((block, token_set))
    threshold = config["thresholds"]["paragraph_jaccard"]
    output = []
    for index, (left, left_set) in enumerate(eligible):
        for right, right_set in eligible[index + 1 :]:
            if left.chapter == right.chapter and abs(left.line - right.line) < 6:
                continue
            union = left_set | right_set
            score = len(left_set & right_set) / len(union) if union else 0
            if score >= threshold:
                output.append(
                    {
                        "score": round(score, 3),
                        "left": {"chapter": left.chapter, "line": left.line, "text": left.text[:180]},
                        "right": {"chapter": right.chapter, "line": right.line, "text": right.text[:180]},
                    }
                )
    return sorted(output, key=lambda item: -item["score"])[: config["thresholds"]["similarity_report_limit"]]


def structural_checks(text: str, headings: list[dict[str, Any]], config: dict[str, Any]) -> dict[str, Any]:
    title_lines = [heading["title"] for heading in headings]
    required = []
    for rule in config.get("required_structure", []):
        count = sum(bool(re.search(rule["pattern"], title, flags=re.IGNORECASE)) for title in title_lines)
        ok = rule.get("min", 1) <= count <= rule.get("max", 10**9)
        required.append({**rule, "actual": count, "status": "pass" if ok else "signal"})
    markers = []
    for marker in config.get("forbidden_markers", []):
        hits = [index for index, line in enumerate(text.splitlines(), 1) if re.search(marker, line, flags=re.IGNORECASE)]
        if hits:
            markers.append({"pattern": marker, "lines": hits[:50]})
    return {"required": required, "forbidden_markers": markers}


def reference_checks(text: str) -> dict[str, Any]:
    urls = URL_RE.findall(text)
    counts = Counter(urls)
    malformed = [url for url in urls if not re.match(r"^https?://[^.\s]+\.[^\s]+$", url)]
    markdown_targets = re.findall(r"\[[^\]]+\]\(([^)]+)\)", text)
    non_http_targets = [target for target in markdown_targets if not re.match(r"^(https?://|#|mailto:)", target)]
    return {
        "url_count": len(urls),
        "unique_url_count": len(set(urls)),
        "duplicate_urls": {url: count for url, count in sorted(counts.items()) if count > 1},
        "possibly_malformed_urls": sorted(set(malformed)),
        "relative_or_unrecognized_markdown_targets": sorted(set(non_http_targets)),
    }


def construction_metrics(text: str, total_words: int, config: dict[str, Any]) -> list[dict[str, Any]]:
    output = []
    for rule in config.get("constructions", []):
        count = len(re.findall(rule["pattern"], text, flags=re.IGNORECASE | re.MULTILINE))
        per_1k = count * 1000 / total_words if total_words else 0
        output.append(
            {
                "name": rule["name"],
                "pattern": rule["pattern"],
                "count": count,
                "per_1000_words": round(per_1k, 3),
                "max_per_1000": rule.get("max_per_1000"),
                "status": "signal" if rule.get("max_per_1000") is not None and per_1k > rule["max_per_1000"] else "within_profile",
            }
        )
    return output


def terminology_metrics(text: str, config: dict[str, Any]) -> list[dict[str, Any]]:
    normalized_text = normalize(text)
    output = []
    for rule in config.get("terminology_sets", []):
        preferred = {term: phrase_count(normalized_text, term) for term in rule.get("preferred", [])}
        variants = {term: phrase_count(normalized_text, term) for term in rule.get("flagged_variants", [])}
        variants = {term: count for term, count in variants.items() if count}
        output.append(
            {
                "concept": rule["concept"],
                "preferred_counts": preferred,
                "flagged_variant_counts": variants,
                "status": "signal" if variants else "within_profile",
                "note": rule.get("note", ""),
            }
        )
    return output


def analyze(source: Path, config_path: Path) -> dict[str, Any]:
    raw = source.read_bytes()
    text = raw.decode("utf-8-sig")
    config_raw = config_path.read_bytes()
    config = json.loads(config_raw.decode("utf-8-sig"))
    blocks, headings = parse_markdown(text, config)
    included = set(config["analysis"]["primary_content_types"])
    primary_blocks = [block for block in blocks if block.kind in included]
    primary_text = "\n\n".join(block.text for block in primary_blocks)
    primary_tokens = words(primary_text)
    sentences = [sentence for block in primary_blocks for sentence in sentence_split(block.text)]
    sentence_lengths = [len(words(sentence)) for sentence in sentences if words(sentence)]
    paragraph_lengths = [len(words(block.text)) for block in primary_blocks]
    normalized_paragraphs: dict[str, list[Block]] = defaultdict(list)
    for block in primary_blocks:
        norm = normalize(block.text)
        if len(norm) >= config["thresholds"]["exact_paragraph_min_chars"]:
            normalized_paragraphs[norm].append(block)
    exact_duplicates = [
        {
            "normalized_text": norm[:220],
            "count": len(items),
            "locations": [{"chapter": item.chapter, "line": item.line} for item in items],
        }
        for norm, items in normalized_paragraphs.items()
        if len(items) > 1
    ]
    starts = Counter()
    start_size = config["thresholds"]["paragraph_start_words"]
    for block in primary_blocks:
        token_list = words(block.text)
        if len(token_list) >= start_size:
            starts[" ".join(token_list[:start_size])] += 1
    repeated_starts = [
        {"start": start, "count": count}
        for start, count in starts.most_common()
        if count >= config["thresholds"]["paragraph_start_min_count"]
    ][: config["thresholds"]["paragraph_start_report_limit"]]
    chapter_words = Counter()
    content_type_words = Counter()
    for block in blocks:
        count = len(words(block.text))
        content_type_words[block.kind] += count
        if block.kind in included:
            chapter_words[block.chapter] += count
    lexical = {
        "token_count": len(primary_tokens),
        "unique_tokens": len(set(primary_tokens)),
        "type_token_ratio": round(len(set(primary_tokens)) / len(primary_tokens), 4) if primary_tokens else 0,
        "msttr_100": round(msttr(primary_tokens), 4),
        "hapax_ratio": round(sum(count == 1 for count in Counter(primary_tokens).values()) / len(set(primary_tokens)), 4) if primary_tokens else 0,
    }
    terms = term_metrics(blocks, config)
    structures = structural_checks(text, headings, config)
    constructions = construction_metrics(primary_text, len(primary_tokens), config)
    terminology = terminology_metrics(primary_text, config)
    signals: list[dict[str, Any]] = []
    if len(primary_tokens) < config["thresholds"]["minimum_primary_words"]:
        signals.append({"id": "TEXT_TOO_SHORT", "severity": "critical" if not primary_tokens else "high", "evidence": len(primary_tokens)})
    for term in terms:
        if term["status"] == "signal":
            signals.append({"id": "TERM_SATURATION", "severity": "medium", "term": term["term"], "evidence": term["per_1000_words"], "threshold": term["max_per_1000"]})
    if exact_duplicates:
        signals.append({"id": "EXACT_PARAGRAPH_REPETITION", "severity": "high", "evidence": len(exact_duplicates)})
    for item in structures["required"]:
        if item["status"] == "signal":
            signals.append({"id": "INCOMPLETE_STRUCTURE", "severity": "critical", "evidence": item})
    if structures["forbidden_markers"]:
        signals.append({"id": "FORBIDDEN_MARKERS", "severity": "high", "evidence": structures["forbidden_markers"]})
    for item in constructions:
        if item["status"] == "signal":
            signals.append({"id": "CONSTRUCTION_SATURATION", "severity": "medium", "construction": item["name"], "evidence": item["per_1000_words"], "threshold": item["max_per_1000"]})
    for item in terminology:
        if item["status"] == "signal":
            signals.append({"id": "TERMINOLOGY_INCONSISTENCY", "severity": "medium", "concept": item["concept"], "evidence": item["flagged_variant_counts"]})
    result = {
        "schema_version": SCHEMA_VERSION,
        "analyzer_version": VERSION,
        "source": {"path": str(source), "sha256": sha256_bytes(raw), "bytes": len(raw)},
        "profile": {"path": str(config_path), "id": config["profile_id"], "sha256": sha256_bytes(config_raw), "language": config["language"], "genre": config["genre"], "audience": config["audience"]},
        "scope": {"primary_content_types": sorted(included), "content_type_words": dict(sorted(content_type_words.items())), "limitations": config["analysis"]["limitations"]},
        "metrics": {
            "words": len(primary_tokens),
            "sentences": len(sentences),
            "paragraphs": len(primary_blocks),
            "sentence_length_words": distribution(sentence_lengths),
            "paragraph_length_words": distribution(paragraph_lengths),
            "lexical_diversity": lexical,
            "readability": readability(primary_tokens, sentences, config["language"]),
            "chapter_words": dict(sorted(chapter_words.items())),
            "tracked_terms": terms,
            "constructions": constructions,
            "terminology": terminology,
            "repeated_paragraph_starts": repeated_starts,
            "exact_duplicate_paragraphs": exact_duplicates,
            "repeated_ngrams": repeated_ngrams(primary_blocks, config),
            "similar_paragraphs": similar_paragraphs(primary_blocks, config),
            "structure": structures,
            "references": reference_checks(text),
        },
        "signals": signals,
        "interpretation_contract": "Signals require semantic editorial review. Absence of a signal is not proof of quality, originality, safety, or human authorship.",
    }
    result["reproducibility_hash"] = sha256_bytes(canonical_json(result).encode("utf-8"))
    return result


def markdown_report(result: dict[str, Any]) -> str:
    metrics = result["metrics"]
    lines = [
        "# Deterministic editorial signal report",
        "",
        f"- Analyzer: `{result['analyzer_version']}`",
        f"- Source SHA-256: `{result['source']['sha256']}`",
        f"- Profile: `{result['profile']['id']}` (`{result['profile']['sha256']}`)",
        f"- Reproducibility hash: `{result['reproducibility_hash']}`",
        f"- Primary words: {metrics['words']:,}",
        f"- Signals: {len(result['signals'])}",
        "",
        "## Scope and limits",
        "",
        result["interpretation_contract"],
        "",
    ]
    for limitation in result["scope"]["limitations"]:
        lines.append(f"- {limitation}")
    lines.extend(["", "## Signals", ""])
    if not result["signals"]:
        lines.append("No configured threshold signals. This is not an editorial approval.")
    else:
        lines.extend(f"- **{item['severity']} — {item['id']}**: `{canonical_json(item)}`" for item in result["signals"])
    lines.extend(["", "## Tracked terms", "", "| Term | Count | Per 1,000 | Profile max | Status |", "|---|---:|---:|---:|---|"])
    for item in metrics["tracked_terms"]:
        maximum = "—" if item["max_per_1000"] is None else str(item["max_per_1000"])
        lines.append(f"| {item['term']} | {item['count']} | {item['per_1000_words']} | {maximum} | {item['status']} |")
    lines.extend(["", "## Distribution", "", f"- Sentence length: `{canonical_json(metrics['sentence_length_words'])}`", f"- Paragraph length: `{canonical_json(metrics['paragraph_length_words'])}`", f"- Lexical diversity: `{canonical_json(metrics['lexical_diversity'])}`", f"- Readability: `{canonical_json(metrics['readability'])}`", "", "## Repetition and similarity", "", f"- Exact duplicate paragraphs: {len(metrics['exact_duplicate_paragraphs'])}", f"- Repeated n-grams reported: {len(metrics['repeated_ngrams'])}", f"- Similar paragraph pairs reported: {len(metrics['similar_paragraphs'])}", f"- Repeated paragraph starts reported: {len(metrics['repeated_paragraph_starts'])}", "", "## Structure and references", "", f"- Structure: `{canonical_json(metrics['structure'])}`", f"- References: `{canonical_json(metrics['references'])}`", ""])
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--config", required=True, type=Path)
    parser.add_argument("--output-json", type=Path)
    parser.add_argument("--output-report", type=Path)
    args = parser.parse_args(argv)
    try:
        result = analyze(args.input, args.config)
        encoded = json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
        if args.output_json:
            args.output_json.parent.mkdir(parents=True, exist_ok=True)
            args.output_json.write_text(encoded, encoding="utf-8")
        else:
            print(encoded, end="")
        if args.output_report:
            args.output_report.parent.mkdir(parents=True, exist_ok=True)
            args.output_report.write_text(markdown_report(result), encoding="utf-8")
    except (OSError, UnicodeError, json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
        print(json.dumps({"error": type(error).__name__, "message": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
