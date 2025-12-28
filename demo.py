"""
Demo script for Compliance Auditor
"""
from analyzer import PolicyAnalyzer
import json

def run_demo():
    """Run demonstration of compliance auditor"""
    analyzer = PolicyAnalyzer()
    
    print("=" * 60)
    print("COMPLIANCE AUDITOR DEMONSTRATION")
    print("=" * 60)
    
    # Test cases with different policy quality levels
    test_cases = [
        {
            "name": "Minimal Security Policy",
            "framework": "SOC2",
            "policy": """
            Information Security Policy
            
            We use passwords to protect our systems.
            Data is stored on secure servers.
            Employees receive security training.
            """
        },
        {
            "name": "Basic Privacy Policy", 
            "framework": "GDPR",
            "policy": """
            Privacy Policy
            
            We collect customer data for business purposes.
            Personal information is stored securely.
            Customers can request access to their data.
            We do not sell personal information to third parties.
            """
        },
        {
            "name": "Healthcare Security Policy",
            "framework": "HIPAA", 
            "policy": """
            Healthcare Information Security
            
            HIPAA Security Officer: Dr. Jane Smith
            Workforce receives annual HIPAA training
            Unique user IDs required for patient record access
            Audit logs track all PHI access
            Physical access controls protect medical facilities
            """
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n{i}. ANALYZING: {test_case['name']} ({test_case['framework']})")
        print("-" * 50)
        
        result = analyzer.analyze_policy(test_case['policy'], test_case['framework'])
        
        # Display key results
        print(f"Risk Score: {result['risk_score']}/100 ({result['risk_level']} Risk)")
        print(f"Audit Ready: {result['audit_readiness']}")
        print(f"Missing Controls: {len(result['missing_controls'])}")
        print(f"Critical Gaps: {len(result['critical_gaps'])}")
        
        # Show some missing controls
        if result['missing_controls']:
            print("\nKey Missing Controls:")
            for control in result['missing_controls'][:3]:
                print(f"  • {control}")
        
        # Show critical gaps
        if result['critical_gaps']:
            print("\nCritical Issues:")
            for gap in result['critical_gaps'][:2]:
                print(f"  • {gap['control']}: {gap['issue']}")
        
        # Show recommendations
        if result['recommendations']:
            print("\nTop Recommendations:")
            for rec in result['recommendations'][:2]:
                print(f"  • {rec}")
    
    print("\n" + "=" * 60)
    print("COMPREHENSIVE POLICY TEST")
    print("=" * 60)
    
    # Test with comprehensive policy
    comprehensive_policy = """
    Enterprise Information Security and Privacy Policy
    
    Access Control: Multi-factor authentication required for all users with role-based access controls.
    Network Security: Enterprise firewalls and intrusion detection systems protect infrastructure.
    Data Protection: AES-256 encryption for data at rest and TLS 1.3 for data in transit.
    Monitoring: 24/7 security monitoring with comprehensive audit logging and alerting.
    Incident Response: Formal incident response procedures with trained response team.
    Business Continuity: Automated backups with tested disaster recovery procedures.
    Privacy Protection: Privacy notices provided with consent mechanisms and data subject rights.
    Compliance: Regular security assessments and compliance audits conducted.
    """
    
    print("\nAnalyzing comprehensive policy against all frameworks:")
    
    for framework in ["SOC2", "GDPR", "HIPAA"]:
        result = analyzer.analyze_policy(comprehensive_policy, framework)
        print(f"\n{framework}: Risk Score {result['risk_score']}/100 ({result['risk_level']}), "
              f"Audit Ready: {result['audit_readiness']}")

if __name__ == "__main__":
    run_demo()