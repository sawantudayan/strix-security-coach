"""CLI interface for Strix Security Coach."""

import argparse
import sys
from pathlib import Path

from strix.coach.coach import SecurityCoach
from strix.coach.formatters import format_coach_response, format_vulnerability_list
from strix.coach.loader import load_strix_run
from strix.coach.prompts import WELCOME_MESSAGE


def main():
    """Main entry point for Strix Security Coach."""
    parser = argparse.ArgumentParser(
        description="Strix Security Coach - Learn from your vulnerabilities",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s                           # Start interactive coach with latest run
  %(prog)s --run-id my-scan          # Use specific run
  %(prog)s --explain 1               # Explain finding #1
  %(prog)s --fix 2 --language python # Generate Python fix for finding #2
        """,
    )

    parser.add_argument(
        "--run-id",
        type=str,
        help="Strix run ID/directory (default: latest in strix_runs/)",
    )
    parser.add_argument(
        "--model",
        type=str,
        help="LLM model to use (e.g., anthropic/claude-opus-5, openai/gpt-5.4)",
    )
    parser.add_argument(
        "--explain",
        type=int,
        metavar="N",
        help="Explain vulnerability #N and exit",
    )
    parser.add_argument(
        "--fix",
        type=int,
        metavar="N",
        help="Generate secure code fix for vulnerability #N",
    )
    parser.add_argument(
        "--language",
        type=str,
        default="python",
        help="Programming language for code examples (default: python)",
    )
    parser.add_argument(
        "--ask",
        type=str,
        metavar="QUESTION",
        help="Ask a question about a vulnerability (use with --vuln N)",
    )
    parser.add_argument(
        "--vuln",
        type=int,
        metavar="N",
        help="Vulnerability index for --ask",
    )

    args = parser.parse_args()

    # Load Strix run
    try:
        print("Loading Strix vulnerabilities...", file=sys.stderr)
        run_data = load_strix_run(args.run_id)
        vulnerabilities = run_data["vulnerabilities"]
        run_info = run_data["run_info"]

        if not vulnerabilities:
            print("❌ No vulnerabilities found in this run.")
            sys.exit(0)

        print(f"✅ Loaded {len(vulnerabilities)} vulnerabilities", file=sys.stderr)
        if run_info.get("run_name"):
            print(f"   Run: {run_info['run_name']}", file=sys.stderr)

    except FileNotFoundError as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)

    # Initialize coach
    coach = SecurityCoach(vulnerabilities, model=args.model)

    # Handle non-interactive modes
    if args.explain is not None:
        print(format_coach_response(coach.explain_vulnerability(args.explain - 1)))
        sys.exit(0)

    if args.fix is not None:
        print(format_coach_response(coach.generate_fix(args.fix - 1, args.language)))
        sys.exit(0)

    if args.ask is not None:
        if args.vuln is None:
            print("❌ Use --vuln N with --ask", file=sys.stderr)
            sys.exit(1)
        print(format_coach_response(coach.ask_question(args.ask, args.vuln - 1)))
        sys.exit(0)

    # Interactive mode
    interactive_loop(coach, vulnerabilities)


def interactive_loop(coach: SecurityCoach, vulnerabilities: list) -> None:
    """Run the interactive coach loop."""
    print(WELCOME_MESSAGE)
    print(format_vulnerability_list(vulnerabilities))

    current_vuln = None

    while True:
        try:
            user_input = input("\n💬 You: ").strip()

            if not user_input:
                continue

            # Check for exit commands
            if user_input.lower() in ("quit", "exit", "q"):
                print("\n👋 Stay secure!")
                break

            # Check for numbered explanations
            if user_input.isdigit():
                vuln_num = int(user_input)
                if 1 <= vuln_num <= len(vulnerabilities):
                    current_vuln = vuln_num - 1
                    print(f"\n📋 Explaining vulnerability #{vuln_num}...")
                    response = coach.explain_vulnerability(current_vuln)
                    print(format_coach_response(response))
                    continue
                else:
                    print(f"❌ Invalid number. Choose 1-{len(vulnerabilities)}")
                    continue

            # Check for fix command
            if user_input.startswith("fix "):
                parts = user_input.split()
                if len(parts) >= 2 and parts[1].isdigit():
                    vuln_num = int(parts[1])
                    if 1 <= vuln_num <= len(vulnerabilities):
                        current_vuln = vuln_num - 1
                        language = parts[2] if len(parts) > 2 else "python"
                        print(f"\n🔧 Generating secure code fix...")
                        response = coach.generate_fix(current_vuln, language)
                        print(format_coach_response(response))
                        continue

            # Check for code command
            if user_input.startswith("code "):
                parts = user_input.split()
                if len(parts) >= 3:
                    vuln_num_str = parts[1]
                    language = parts[2]
                    if vuln_num_str.isdigit():
                        vuln_num = int(vuln_num_str)
                        if 1 <= vuln_num <= len(vulnerabilities):
                            current_vuln = vuln_num - 1
                            print(f"\n🔧 Generating {language} code fix...")
                            response = coach.generate_fix(current_vuln, language)
                            print(format_coach_response(response))
                            continue

            # Otherwise, ask a question about the current vulnerability
            if current_vuln is not None:
                response = coach.ask_question(user_input, current_vuln)
                print(format_coach_response(response))
            else:
                print("\n❌ Please select a vulnerability first (type 1-5 or type a number)")

        except KeyboardInterrupt:
            print("\n\n👋 See you next time!")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")
            import traceback

            traceback.print_exc()


if __name__ == "__main__":
    main()
