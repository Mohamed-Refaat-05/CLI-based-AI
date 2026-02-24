import sys
from validator import validate_input
from sanitizer import sanitize_code
from llm_client import generate_tests
from output_enforcer import enforce_output

def main():
    if sys.stdin.isatty():
        if len(sys.argv) != 2:
            print("Error: This tool only generates unit tests for functions.")
            return
        with open(sys.argv[1], "r") as f:
            source_code = f.read()
    else:
        source_code = sys.stdin.read()

    try:
        validate_input(source_code)
        sanitized = sanitize_code(source_code)
        output = generate_tests(sanitized)
        enforce_output(output)
        print(output)
    except Exception:
        print("Error")

    

if __name__ == "__main__":
    main()