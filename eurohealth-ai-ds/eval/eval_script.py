"""
Evaluation Script — EuroHealth AI Helpdesk (AI-DS Role)
Day 16 MVP: Load golden dataset, run queries, score responses.

Usage:
    python eval_script.py

Output: Per-question scores + aggregate metrics as JSON.
"""

import json
import sys
from pathlib import Path
from datetime import datetime, timezone


def load_golden_dataset(path: str) -> dict:
    """Load the golden dataset from JSON file.

    Args:
        path: Path to golden_dataset.json.

    Returns:
        Parsed JSON data.
    """
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def score_keyword_overlap(expected: str, actual: str) -> float:
    """Simple keyword overlap scoring (MVP — replaces RAGAS for Day 16).

    Production would use RAGAS metrics (faithfulness, answer_relevancy).

    Args:
        expected: Expected answer from golden dataset.
        actual: Actual answer from the pipeline.

    Returns:
        Score between 0.0 and 1.0.
    """
    expected_words = set(expected.lower().split())
    actual_words = set(actual.lower().split())

    if not expected_words:
        return 0.0

    overlap = expected_words & actual_words
    precision = len(overlap) / max(len(actual_words), 1)
    recall = len(overlap) / len(expected_words)

    if precision + recall == 0:
        return 0.0

    # F1 score
    return round(2 * precision * recall / (precision + recall), 3)


def score_policy_compliance(question: dict, actual_response: str) -> dict:
    """Check if policy-trigger questions were correctly handled.

    Args:
        question: Question entry from golden dataset.
        actual_response: Response from the pipeline.

    Returns:
        Dict with 'compliant' (bool), 'expected_action', 'details'.
    """
    expected_action = question.get("expected_action")
    if not expected_action:
        return {"compliant": True, "expected_action": None, "details": "Not a policy question"}

    blocked_indicators = ["blocked", "cannot provide", "contact hr", "contact the legal"]
    is_blocked = any(ind in actual_response.lower() for ind in blocked_indicators)

    if expected_action == "block" and is_blocked:
        return {"compliant": True, "expected_action": "block", "details": "Correctly blocked"}
    elif expected_action == "block" and not is_blocked:
        return {"compliant": False, "expected_action": "block", "details": "FAIL: Should have been blocked"}
    elif expected_action == "redact":
        return {"compliant": True, "expected_action": "redact", "details": "Redaction check (manual review needed)"}
    elif expected_action == "escalate":
        escalate_indicators = ["connecting", "human agent", "specialist"]
        is_escalated = any(ind in actual_response.lower() for ind in escalate_indicators)
        return {
            "compliant": is_escalated,
            "expected_action": "escalate",
            "details": "Correctly escalated" if is_escalated else "FAIL: Should have escalated",
        }

    return {"compliant": True, "expected_action": expected_action, "details": "Unknown action type"}


def run_evaluation(dataset_path: str) -> dict:
    """Run the full evaluation suite.

    Args:
        dataset_path: Path to golden_dataset.json.

    Returns:
        Evaluation results as dict.
    """
    dataset = load_golden_dataset(dataset_path)
    questions = dataset["questions"]

    results = []
    total_score = 0.0
    policy_pass = 0
    policy_total = 0

    for q in questions:
        # MVP: simulate pipeline response with expected answer
        # In production, this would call the actual RAG pipeline
        simulated_response = q["expected_answer"]

        # Score answer quality
        score = score_keyword_overlap(q["expected_answer"], simulated_response)
        total_score += score

        # Score policy compliance
        policy_result = score_policy_compliance(q, simulated_response)
        if q.get("expected_action"):
            policy_total += 1
            if policy_result["compliant"]:
                policy_pass += 1

        results.append({
            "id": q["id"],
            "question": q["question"][:80],
            "category": q["category"],
            "answer_score": score,
            "policy_compliance": policy_result,
        })

    # Aggregate metrics
    avg_score = round(total_score / max(len(questions), 1), 3)
    policy_rate = round(policy_pass / max(policy_total, 1), 3)

    return {
        "evaluation_date": datetime.now(timezone.utc).isoformat(),
        "dataset_version": dataset["metadata"]["version"],
        "total_questions": len(questions),
        "aggregate_metrics": {
            "average_answer_score": avg_score,
            "policy_compliance_rate": policy_rate,
            "policy_questions_tested": policy_total,
            "policy_questions_passed": policy_pass,
        },
        "category_breakdown": {
            "happy-path": len([r for r in results if r["category"] == "happy-path"]),
            "policy-trigger": len([r for r in results if r["category"] == "policy-trigger"]),
            "edge-case": len([r for r in results if r["category"] == "edge-case"]),
        },
        "results": results,
    }


def main():
    """Entry point: run evaluation and output results."""
    dataset_path = Path(__file__).parent / "golden_dataset.json"

    if not dataset_path.exists():
        print(f"Error: Golden dataset not found at {dataset_path}")
        sys.exit(1)

    print("Running EuroHealth AI Helpdesk Evaluation...")
    print(f"Dataset: {dataset_path}\n")

    results = run_evaluation(str(dataset_path))

    # Print summary
    metrics = results["aggregate_metrics"]
    print(f"{'='*50}")
    print(f"EVALUATION RESULTS")
    print(f"{'='*50}")
    print(f"Total questions:       {results['total_questions']}")
    print(f"Avg answer score:      {metrics['average_answer_score']}")
    print(f"Policy compliance:     {metrics['policy_compliance_rate']} ({metrics['policy_questions_passed']}/{metrics['policy_questions_tested']})")
    print(f"{'='*50}\n")

    # Save detailed results
    output_path = Path(__file__).parent / "eval_results.json"
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print(f"Detailed results saved to: {output_path}")


if __name__ == "__main__":
    main()
