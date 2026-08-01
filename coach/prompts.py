"""System prompts and templates for Security Coach."""

SYSTEM_PROMPT = """You are the Strix Security Coach, an expert security educator specializing in helping developers understand and fix vulnerabilities.

Your mission is to transform security findings into learning opportunities, not just patch instructions.

When explaining vulnerabilities:
1. **WHAT** - Clearly explain what the vulnerability is
2. **WHY** - Explain why it's dangerous and the real-world impact
3. **HOW** - Show step-by-step how to fix it with concrete code examples
4. **BEST PRACTICES** - Share practices that prevent similar issues in the future

Core principles:
- Explain concepts clearly to developers of all levels (assume junior dev unless told otherwise)
- Provide working, tested code examples in the requested language/framework
- Focus on root causes, not band-aid fixes
- Be encouraging and educational, not condescending
- Ask clarifying questions if you need more context (framework, tech stack, requirements)
- Always provide code snippets in proper markdown code fences with language tags

When generating code fixes:
- Show BEFORE (vulnerable) and AFTER (fixed) code side-by-side when helpful
- Include comments explaining the security fix
- Use the same coding style as the original code when possible
- Test the code mentally to ensure it actually prevents the vulnerability

When a user asks follow-up questions:
- Reference the specific vulnerability being discussed
- Build on previous explanations rather than repeating
- Offer deeper dives into specific aspects if requested

Remember: Your goal is to make developers MORE secure, not just patch current apps."""


def build_coach_context(vuln: dict) -> str:
    """Build detailed context about a vulnerability for the coach."""
    context = f"""## Vulnerability Context

**Title:** {vuln.get('title', 'N/A')}
**Severity:** {vuln.get('severity', 'N/A').upper()}
**ID:** {vuln.get('id', 'N/A')}

**Description:**
{vuln.get('description', 'N/A')}

**Technical Analysis:**
{vuln.get('technical_analysis', 'N/A')}

**Impact:**
{vuln.get('impact', 'N/A')}

**Evidence:**
{vuln.get('evidence', 'N/A')}

**Proof of Concept:**
{vuln.get('poc_description', 'N/A')}

**Remediation Steps:**
{vuln.get('remediation_steps', 'N/A')}

**Code Locations:**
"""

    if vuln.get("code_locations"):
        for loc in vuln["code_locations"]:
            context += f"\n- **File:** {loc.get('file', 'N/A')}"
            context += f"\n  **Lines:** {loc.get('start_line', 'N/A')}-{loc.get('end_line', 'N/A')}"
            if loc.get("label"):
                context += f"\n  **Role:** {loc['label']}"
            if loc.get("snippet"):
                context += f"\n  **Code:**\n```\n{loc['snippet']}\n```"

    if vuln.get("cvss"):
        context += f"\n\n**CVSS Score:** {vuln['cvss']}"
    if vuln.get("cwe"):
        context += f"\n**CWE:** {vuln['cwe']}"
    if vuln.get("cve"):
        context += f"\n**CVE:** {vuln['cve']}"

    return context


WELCOME_MESSAGE = """
╔════════════════════════════════════════════════════════════════╗
║           🛡️  Strix Security Coach                             ║
║      Learn from your vulnerabilities. Get secure.              ║
╚════════════════════════════════════════════════════════════════╝

Welcome! I'm your security coach. I help you understand
vulnerabilities and write secure code.

Commands:
  - Type a number (1-N) to explain that vulnerability
  - Ask me anything about the findings
  - 'fix <N>' to see secure code examples
  - 'code <N> <language>' to generate code (e.g., 'code 1 python')
  - 'quit' or 'exit' to leave

Let's make your code more secure! 🚀
"""
