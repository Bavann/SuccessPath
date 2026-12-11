def build_answer(query, results):
    if not results:
        return (
            "I could not find a close match in the current knowledge base. "
            "Try different keywords, or ask an administrator to add a verified record."
        )
    names = ", ".join(item["scheme"]["name"] for item in results[:3])
    return (
        f"I found {len(results)} potentially relevant knowledge-base record(s) for your question. "
        f"The closest matches are: {names}. These are retrieval matches, not a guarantee that "
        "you qualify. Check each source and confirm current rules with the responsible authority. "
        "The bundled records are fictional demo data."
    )
