#!/usr/bin/env python3
"""
Quick Start Guide - Interactive Tutorial for Compliance Auditor
"""

import json
from analyzer import PolicyAnalyzer

def main():
    print("🏛️  COMPLIANCE AUDITOR - INTERACTIVE TUTORIAL")
    print("=" * 50)
    
    # Initialize analyzer
    analyzer = PolicyAnalyzer()
    
    print("\n✅ System initialized successfully!")
    print("\nThis tutorial will show you how to use the Compliance Auditor.")
    
    # Tutorial Step 1: Basic Analysis
    print("\n" + "="*50)
    print("STEP 1: BASIC POLICY ANALYSIS")
    print("="*50)
    
    sample_policy = """
    XYZ Company Security Policy
    
    1. All employees must use strong passwords
    2. Data is stored on secure servers  
    3. Regular security training is provided
    4. Antivirus software is installed on all computers
    """
    
    print("Sample Policy:")
    print(sample_policy)
    print("\nAnalyzing against SOC2 framework...")
    
    result = analyzer.analyze_policy(sample_policy, "SOC2")
    
    print(f"\n📊 RESULTS:")
    print(f"   Framework: {result['framework']}")
    print(f"   Risk Score: {result['risk_score']}/100")
    print(f"   Risk Level: {result['risk_level']}")
    print(f"   Audit Ready: {result['audit_readiness']}")
    print(f"   Missing Controls: {len(result['missing_controls'])}")
    print(f"   Critical Issues: {len(result['critical_gaps'])}")
    
    # Tutorial Step 2: Framework Comparison  
    print("\n" + "="*50)
    print("STEP 2: MULTI-FRAMEWORK COMPARISON")
    print("="*50)
    
    comprehensive_policy = """
    Enterprise Security & Privacy Policy
    
    - Multi-factor authentication required for all users
    - AES-256 encryption for data at rest and TLS 1.3 for transit
    - 24/7 security monitoring with incident response team
    - Regular vulnerability assessments and penetration testing
    - Business continuity plan tested quarterly
    - Privacy notice provided with consent mechanisms
    - Data subject rights procedures implemented
    - HIPAA training for healthcare staff
    - Audit logging for all system access
    """
    
    print("Comprehensive Policy Analysis:")
    print(comprehensive_policy)
    
    frameworks = ["SOC2", "GDPR", "HIPAA"]
    print(f"\n{'Framework':<8} {'Risk Score':<10} {'Risk Level':<10} {'Audit Ready'}")
    print("-" * 50)
    
    for framework in frameworks:
        result = analyzer.analyze_policy(comprehensive_policy, framework)
        print(f"{framework:<8} {result['risk_score']:>3d}/100    {result['risk_level']:<10} {result['audit_readiness']}")
    
    # Tutorial Step 3: Sample File Analysis
    print("\n" + "="*50)  
    print("STEP 3: SAMPLE FILE ANALYSIS")
    print("="*50)
    
    print("Testing with comprehensive sample policies...")
    
    sample_files = {
        "SOC2": "samples/soc2_comprehensive_policy.txt",
        "GDPR": "samples/gdpr_comprehensive_policy.txt",
        "HIPAA": "samples/hipaa_comprehensive_policy.txt"
    }
    
    for framework, filename in sample_files.items():
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                policy_text = f.read()
            
            result = analyzer.analyze_policy(policy_text, framework)
            print(f"\n📄 {framework} Comprehensive Policy:")
            print(f"   Risk Score: {result['risk_score']}/100 ({result['risk_level']})")
            print(f"   Audit Ready: {result['audit_readiness']}")
            print(f"   Missing: {len(result['missing_controls'])} controls")
            
            if result['critical_gaps']:
                print(f"   Critical Issues: {len(result['critical_gaps'])}")
                for gap in result['critical_gaps'][:2]:
                    print(f"     • {gap['control']}: {gap['issue']}")
                    
        except FileNotFoundError:
            print(f"   ⚠️  Sample file not found: {filename}")
    
    # Tutorial Step 4: Usage Instructions
    print("\n" + "="*50)
    print("STEP 4: HOW TO USE THE SYSTEM")
    print("="*50)
    
    print("\n🚀 COMMAND LINE USAGE:")
    print("   # Sample analysis")
    print("   python cli.py --framework SOC2 --sample --pretty")
    print("   ")
    print("   # Analyze your policy file")
    print("   python cli.py --framework GDPR --file your_policy.txt --pretty")
    print("   ")
    print("   # Direct text analysis")
    print('   python cli.py --framework HIPAA --text "Your policy text..." --pretty')
    
    print("\n🌐 API USAGE:")
    print("   # Start API server")
    print("   python api.py")
    print("   # Available at: http://localhost:8000")
    print("   # Documentation: http://localhost:8000/docs")
    
    print("\n🐍 PYTHON USAGE:")
    print("   from analyzer import PolicyAnalyzer")
    print("   analyzer = PolicyAnalyzer()")
    print('   result = analyzer.analyze_policy("Your policy", "SOC2")')
    print("   print(result)")
    
    print("\n🧪 TESTING:")
    print("   python test_runner.py    # Comprehensive tests")
    print("   python demo.py          # Interactive demo")
    
    # Tutorial Step 5: Understanding Results
    print("\n" + "="*50)
    print("STEP 5: UNDERSTANDING RESULTS")
    print("="*50)
    
    print("\n📊 RISK SCORING:")
    print("   • 0-30:   Low Risk    (Good compliance)")
    print("   • 31-70:  Medium Risk (Some attention needed)")
    print("   • 71-100: High Risk   (Significant gaps)")
    
    print("\n🎯 AUDIT READINESS:")
    print("   • Ready:     ≤70 risk, no critical gaps")
    print("   • Not Ready: >70 risk or critical issues present")
    
    print("\n📋 OUTPUT FIELDS:")
    print("   • framework:        The compliance standard analyzed")
    print("   • risk_score:       Numeric score (0-100)")
    print("   • risk_level:       Low/Medium/High classification")
    print("   • missing_controls: List of unaddressed requirements")
    print("   • critical_gaps:    High-priority issues needing attention")
    print("   • recommendations:  Specific steps to improve compliance")
    print("   • audit_readiness:  Overall readiness assessment")
    
    # Conclusion
    print("\n" + "="*50)
    print("🎉 TUTORIAL COMPLETE!")
    print("="*50)
    
    print("\nYou now know how to:")
    print("✅ Analyze policies against SOC2, GDPR, and HIPAA")
    print("✅ Interpret risk scores and audit readiness") 
    print("✅ Use the CLI, API, and Python library")
    print("✅ Understand compliance gaps and recommendations")
    
    print("\nNext steps:")
    print("• Try analyzing your own policy documents")
    print("• Use the comprehensive sample policies as references")
    print("• Check the USAGE_GUIDE.md for detailed instructions")
    print("• Run test_runner.py to verify your installation")
    
    print("\nHappy auditing! 🔍")

if __name__ == "__main__":
    main()