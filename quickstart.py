"""
Quick Start Guide for Compliance Auditor
"""

def main():
    print("=" * 60)
    print("COMPLIANCE AUDITOR - QUICK START")
    print("=" * 60)
    print()
    
    print("🏗️  PROJECT SETUP:")
    print("   1. Navigate to ComplianceAuditor folder")
    print("   2. Run: setup.bat (Windows) or setup.sh (Linux/Mac)")
    print("   3. Or manually: python -m venv venv && pip install -r requirements.txt")
    print()
    
    print("🚀  QUICK COMMANDS:")
    print("   Demo:     python demo.py")
    print("   Sample:   python cli.py --framework SOC2 --sample --pretty")
    print("   File:     python cli.py --framework GDPR --file policy.txt")
    print("   API:      python api.py")
    print("   Tests:    python test_compliance.py")
    print()
    
    print("📋  SUPPORTED FRAMEWORKS:")
    print("   • SOC2  - Security, Availability, Processing Integrity")
    print("   • GDPR  - Data Protection, Subject Rights, Accountability") 
    print("   • HIPAA - Administrative, Physical, Technical Safeguards")
    print()
    
    print("📊  OUTPUT FORMAT:")
    print("   {")
    print('     "framework": "SOC2|GDPR|HIPAA",')
    print('     "risk_score": 85,')
    print('     "risk_level": "Low|Medium|High",')
    print('     "missing_controls": [...],')
    print('     "critical_gaps": [...],')
    print('     "recommendations": [...],')
    print('     "audit_readiness": "Ready|Not Ready"')
    print("   }")
    print()
    
    print("🔗  API ENDPOINTS:")
    print("   POST /analyze           - Analyze policy text")
    print("   POST /analyze-file      - Upload and analyze file")
    print("   GET  /analyze/sample/   - Sample analysis")
    print("   GET  /frameworks        - List frameworks") 
    print("   GET  /health           - Health check")
    print("   Docs: http://localhost:8000/docs")
    print()
    
    print("📁  PROJECT STRUCTURE:")
    print("   analyzer.py       - Core analysis engine")
    print("   frameworks.py     - Compliance definitions")
    print("   api.py           - REST API service")
    print("   cli.py           - Command-line interface")
    print("   demo.py          - Interactive demonstration")
    print("   samples/         - Example policy files")
    print()
    
    print("✅  VERIFICATION:")
    print("   Run 'python demo.py' to verify installation")
    print("   Check samples/ folder for example policies")
    print("   API docs available at /docs endpoint")
    print()
    
    print("=" * 60)

if __name__ == "__main__":
    main()