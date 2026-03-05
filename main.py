"""Main CLI interface for AI Security Copilot."""
import argparse
import os
import sys
from scanner import BanditScanner, SemgrepScanner, TrivyScanner
from parser import ResultParser
from risk_engine import RiskCalculator
from ai_engine import VulnerabilityExplainer, OllamaClient
from utils import RepoCloner


def main():
    """Main entry point for CLI."""
    parser = argparse.ArgumentParser(
        description="AI Security Copilot - Scan code for vulnerabilities"
    )
    
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--path", help="Path to local project directory")
    group.add_argument("--repo", help="GitHub repository URL")
    
    parser.add_argument(
        "--output",
        default="reports/scan_results.json",
        help="Output file path for results"
    )
    
    parser.add_argument(
        "--ai-explain",
        action="store_true",
        help="Generate AI explanations for vulnerabilities"
    )
    
    parser.add_argument(
        "--model",
        default="llama3",
        help="Ollama model to use (default: llama3)"
    )
    
    args = parser.parse_args()
    
    # Determine target path
    target_path = args.path
    
    if args.repo:
        print(f"Cloning repository: {args.repo}")
        target_path = RepoCloner.clone(args.repo)
        if not target_path:
            print("Failed to clone repository")
            sys.exit(1)
    
    if not os.path.exists(target_path):
        print(f"Error: Path does not exist: {target_path}")
        sys.exit(1)
    
    print(f"\n{'='*60}")
    print("AI Security Copilot - Vulnerability Scanner")
    print(f"{'='*60}\n")
    print(f"Target: {target_path}\n")
    
    # Initialize parser
    result_parser = ResultParser()
    
    # Run scanners
    print("[1/3] Running Bandit scanner...")
    bandit = BanditScanner(target_path)
    bandit_results = bandit.scan()
    result_parser.add_results(bandit_results, "Bandit")
    print(f"  Found {len(bandit_results)} issues")
    
    print("\n[2/3] Running Semgrep scanner...")
    semgrep = SemgrepScanner(target_path)
    semgrep_results = semgrep.scan()
    result_parser.add_results(semgrep_results, "Semgrep")
    print(f"  Found {len(semgrep_results)} issues")
    
    print("\n[3/3] Running Trivy scanner...")
    trivy = TrivyScanner(target_path)
    trivy_results = trivy.scan()
    result_parser.add_results(trivy_results, "Trivy")
    print(f"  Found {len(trivy_results)} issues")
    
    # Calculate risk
    all_vulns = result_parser.get_all()
    risk_calc = RiskCalculator(all_vulns)
    risk_data = risk_calc.calculate_score()
    
    print(f"\n{'='*60}")
    print("SCAN SUMMARY")
    print(f"{'='*60}")
    print(f"Total Vulnerabilities: {risk_data['total_vulnerabilities']}")
    print(f"Risk Score: {risk_data['risk_score']}")
    print(f"Risk Level: {risk_data['risk_level']}")
    print(f"\nBy Severity:")
    for severity, count in risk_data['severity_breakdown'].items():
        if count > 0:
            print(f"  {severity}: {count}")
    
    # AI Explanation
    if args.ai_explain and all_vulns:
        print(f"\n{'='*60}")
        print("AI ANALYSIS")
        print(f"{'='*60}\n")
        
        client = OllamaClient(model=args.model)
        if not client.check_connection():
            print("Warning: Cannot connect to Ollama. Skipping AI analysis.")
            print("Start Ollama with: ollama serve")
        else:
            explainer = VulnerabilityExplainer(model=args.model)
            top_vulns = risk_calc.get_top_vulnerabilities(limit=3)
            
            print(f"Analyzing top {len(top_vulns)} vulnerabilities...\n")
            
            for i, vuln in enumerate(top_vulns, 1):
                print(f"[{i}] {vuln.get('vulnerability')} - {vuln.get('file')}")
                explanation = explainer.explain(vuln)
                if explanation:
                    print(f"AI Analysis:\n{explanation.get('ai_explanation', 'N/A')}\n")
    
    # Export results
    os.makedirs(os.path.dirname(args.output), exist_ok=True)
    result_parser.export_json(args.output)
    print(f"\nResults exported to: {args.output}")
    print("\nRun the dashboard with: streamlit run dashboard/app.py")


if __name__ == "__main__":
    main()
