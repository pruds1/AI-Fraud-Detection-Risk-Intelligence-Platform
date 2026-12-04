def summarize(cases: list) -> dict:
    by_reason = {}
    for case in cases:
        for reason in case.reasons:
            by_reason[reason] = by_reason.get(reason, 0) + 1
    scores = [case.score for case in cases]
    average = sum(scores) / len(scores) if scores else 0.0
    return {"open_count": len(cases), "average_score": average, "reasons": by_reason}

def render(summary: dict) -> str:
    lines = [f"Open cases: {summary['open_count']}", f"Average score: {summary['average_score']:.2f}"]
    for reason, count in sorted(summary["reasons"].items()):
        lines.append(f"{reason}: {count}")
    return "\n".join(lines) + "\n"
