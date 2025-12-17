def explain(query, retrieved_results):
    explanation = []
    
    explanation.append(
        f"For the hiring requirement: '{query}', the following SHL assessments "
        "were recommended based on skill and role relevance.\n"
    )

    for idx, r in enumerate(retrieved_results, start=1):
        explanation.append(
            f"{idx}. The assessment at {r['assessment_url']} closely matches "
            "the technical or behavioral competencies mentioned in the query."
        )

    explanation.append(
        "\nTogether, these assessments provide a balanced evaluation of both "
        "job-specific skills and workplace behaviors required for the role."
    )

    return "\n".join(explanation)