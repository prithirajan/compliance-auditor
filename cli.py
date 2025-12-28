"""
Command Line Interface for Compliance Auditor
"""
import argparse
import json
import sys
from pathlib import Path
from analyzer import PolicyAnalyzer

def main():
    """Main CLI function"""
    parser = argparse.ArgumentParser(
        description="Compliance Auditor - Analyze policies against SOC2, GDPR, and HIPAA",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python cli.py --framework SOC2 --file policy.txt
  python cli.py --framework GDPR --text "Our privacy policy..."
  python cli.py --framework HIPAA --file policy.txt --output results.json
        """
    )
    
    parser.add_argument(
        '--framework', '-f',
        required=True,
        choices=['SOC2', 'GDPR', 'HIPAA'],
        help='Compliance framework to analyze against'
    )
    
    input_group = parser.add_mutually_exclusive_group(required=False)
    input_group.add_argument(
        '--file',
        type=Path,
        help='Policy file to analyze (.txt, .md, etc.)'
    )
    input_group.add_argument(
        '--text',
        help='Policy text to analyze (use quotes for multi-word)'
    )
    
    parser.add_argument(
        '--output', '-o',
        type=Path,
        help='Output file for results (default: stdout)'
    )
    
    parser.add_argument(
        '--pretty',
        action='store_true',
        help='Pretty print JSON output'
    )
    
    parser.add_argument(
        '--sample',
        action='store_true',
        help='Run analysis on sample policy for demonstration'
    )
    
    args = parser.parse_args()
    
    # Initialize analyzer
    analyzer = PolicyAnalyzer()
    
    try:
        # Get policy text
        if args.sample:
            policy_text = get_sample_policy(args.framework)
            print(f"Running sample analysis for {args.framework}...", file=sys.stderr)
        elif args.file:
            if not args.file.exists():
                print(f"Error: File '{args.file}' not found", file=sys.stderr)
                sys.exit(1)
            
            with open(args.file, 'r', encoding='utf-8') as f:
                policy_text = f.read()
        elif args.text:
            policy_text = args.text
        else:
            print("Error: Must specify --file, --text, or --sample", file=sys.stderr)
            sys.exit(1)
        
        # Perform analysis
        result = analyzer.analyze_policy(policy_text, args.framework)
        
        # Format output
        if args.pretty:
            output = json.dumps(result, indent=2, ensure_ascii=False)
        else:
            output = json.dumps(result, ensure_ascii=False)
        
        # Write output
        if args.output:
            with open(args.output, 'w', encoding='utf-8') as f:
                f.write(output)
            print(f"Results saved to {args.output}", file=sys.stderr)
        else:
            print(output)
        
        # Exit with appropriate code
        if result['audit_readiness'] == 'Ready':
            sys.exit(0)
        else:
            sys.exit(1)
            
    except Exception as e:
        print(f"Error: {str(e)}", file=sys.stderr)
        sys.exit(2)

def get_sample_policy(framework: str) -> str:
    """Get sample policy for demonstration"""
    samples = {
        'SOC2': """
        XYZ Company Information Security Policy
        
        1. Access Control
        All employees must use unique usernames and strong passwords to access company systems.
        Multi-factor authentication is required for administrative access.
        
        2. Network Security
        Our network is protected by enterprise firewalls and intrusion detection systems.
        All external communications use encrypted protocols.
        
        3. Data Protection
        Sensitive data is encrypted both in transit and at rest using AES-256 encryption.
        Regular security assessments are conducted to identify vulnerabilities.
        
        4. Business Continuity
        Daily backups are performed and stored in secure off-site locations.
        Disaster recovery procedures are tested quarterly.
        """,
        'GDPR': """
        ABC Company Privacy Policy
        
        1. Data Collection
        We collect personal information necessary for providing our services.
        Data collection is based on legitimate business interests and customer consent.
        
        2. Data Processing
        Personal data is processed according to specified purposes and retention periods.
        We implement appropriate security measures to protect personal information.
        
        3. Individual Rights
        Data subjects can request access to their personal information.
        Customers may request correction or deletion of their data.
        
        4. Data Transfers
        International data transfers are conducted under appropriate safeguards.
        We maintain records of all processing activities.
        """,
        'HIPAA': """
        MedCorp Healthcare Privacy and Security Policy
        
        1. Administrative Safeguards
        A HIPAA Security Officer is designated to oversee compliance.
        All workforce members receive annual HIPAA training.
        
        2. Physical Safeguards
        Medical facilities have controlled access with badge readers.
        Workstations accessing PHI are secured and monitored.
        
        3. Technical Safeguards
        Electronic PHI access requires unique user identification.
        Audit logs track all PHI access and modifications.
        
        4. Privacy Protections
        PHI is used only for treatment, payment, and healthcare operations.
        Patient authorization is required for non-routine disclosures.
        """
    }
    return samples.get(framework, "Sample policy not available.")

if __name__ == "__main__":
    main()