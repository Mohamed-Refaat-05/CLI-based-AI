def enforce_output(output: str):
    if "```" in output:
        raise ValueError("Error: Invalid output format.")

    if any(word in output.lower() for word in ["explanation", "here is", "this test"]):
        raise ValueError("Error: Invalid output format.")

    if not ("def test_" in output):
        raise ValueError("Error: Invalid output format.")