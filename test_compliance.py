"""
Test Suite for Compliance Auditor
"""
import pytest
import json
from analyzer import PolicyAnalyzer
from frameworks import ComplianceFrameworks, ControlKeywords

class TestPolicyAnalyzer:
    """Test the PolicyAnalyzer class"""
    
    def setup_method(self):
        """Setup for each test method"""
        self.analyzer = PolicyAnalyzer()
    
    def test_analyzer_initialization(self):
        """Test analyzer initializes correctly"""
        assert self.analyzer is not None
        assert self.analyzer.frameworks is not None
        assert self.analyzer.keywords is not None
    
    def test_empty_policy_text(self):
        """Test analysis with empty policy text"""
        result = self.analyzer.analyze_policy("", "SOC2")
        
        assert result["framework"] == "SOC2"
        assert result["risk_score"] == 100
        assert result["risk_level"] == "High"
        assert result["audit_readiness"] == "Not Ready"
        assert len(result["critical_gaps"]) > 0
    
    def test_invalid_framework(self):
        """Test analysis with invalid framework"""
        result = self.analyzer.analyze_policy("Sample policy text", "INVALID")
        
        assert result["risk_score"] == 100
        assert result["risk_level"] == "High"
        assert result["audit_readiness"] == "Not Ready"
    
    def test_soc2_comprehensive_policy(self):
        """Test SOC2 analysis with comprehensive policy"""
        comprehensive_policy = """
        Information Security Policy
        
        Access Control: Multi-factor authentication required for all users.
        Role-based access controls implemented with regular access reviews.
        Unique user identification and strong password policies enforced.
        
        Network Security: Enterprise firewalls protect network perimeter.
        Intrusion detection systems monitor for threats.
        Network segmentation isolates critical systems.
        
        Data Protection: AES-256 encryption for data at rest and in transit.
        TLS 1.3 used for all external communications.
        Regular vulnerability assessments and penetration testing conducted.
        
        System Monitoring: Comprehensive audit logging implemented.
        24/7 security monitoring with automated alerting.
        Incident response procedures documented and tested.
        
        Business Continuity: Automated daily backups with offsite storage.
        Disaster recovery plan tested quarterly.
        Capacity planning and performance monitoring in place.
        
        Privacy: Privacy notice provided to all data subjects.
        Data retention policies implemented with secure disposal.
        Personal data inventory maintained with processing purposes.
        """
        
        result = self.analyzer.analyze_policy(comprehensive_policy, "SOC2")
        
        assert result["framework"] == "SOC2"
        assert result["risk_score"] < 50  # Should be low risk
        assert result["risk_level"] in ["Low", "Medium"]
        assert len(result["missing_controls"]) < 10  # Should have good coverage
    
    def test_gdpr_minimal_policy(self):
        """Test GDPR analysis with minimal policy"""
        minimal_policy = """
        We collect customer data for business purposes.
        Data is stored securely in our systems.
        """
        
        result = self.analyzer.analyze_policy(minimal_policy, "GDPR")
        
        assert result["framework"] == "GDPR"
        assert result["risk_score"] > 70  # Should be high risk
        assert result["risk_level"] == "High"
        assert result["audit_readiness"] == "Not Ready"
        assert len(result["missing_controls"]) > 15  # Many missing controls
        assert len(result["critical_gaps"]) > 3  # Should have critical gaps
    
    def test_hipaa_moderate_policy(self):
        """Test HIPAA analysis with moderate policy"""
        moderate_policy = """
        Healthcare Security Policy
        
        HIPAA Security Officer designated: John Smith
        Annual HIPAA training required for all workforce members
        Unique user identification required for PHI access
        Audit controls implemented for PHI access logging
        Physical access controls protect facilities
        Workstation access restrictions implemented
        Emergency access procedures documented
        PHI used only for treatment, payment, operations
        """
        
        result = self.analyzer.analyze_policy(moderate_policy, "HIPAA")
        
        assert result["framework"] == "HIPAA"
        assert 30 <= result["risk_score"] <= 70  # Should be medium risk
        assert result["risk_level"] in ["Low", "Medium"]
        assert len(result["missing_controls"]) > 0  # Some controls missing
        assert len(result["recommendations"]) > 0  # Should have recommendations

class TestComplianceFrameworks:
    """Test the ComplianceFrameworks class"""
    
    def test_soc2_controls(self):
        """Test SOC2 controls structure"""
        controls = ComplianceFrameworks.get_soc2_controls()
        
        assert "Security" in controls
        assert "Availability" in controls
        assert "Processing_Integrity" in controls
        assert "Confidentiality" in controls
        assert "Privacy" in controls
        
        # Check specific controls exist
        assert "CC6.1" in controls["Security"]
        assert "CC7.3" in controls["Availability"]
    
    def test_gdpr_requirements(self):
        """Test GDPR requirements structure"""
        requirements = ComplianceFrameworks.get_gdpr_requirements()
        
        assert "Lawfulness_of_Processing" in requirements
        assert "Data_Subject_Rights" in requirements
        assert "Data_Protection_by_Design" in requirements
        
        # Check specific articles exist
        assert "Article_6" in requirements["Lawfulness_of_Processing"]
        assert "Article_15" in requirements["Data_Subject_Rights"]
    
    def test_hipaa_requirements(self):
        """Test HIPAA requirements structure"""
        requirements = ComplianceFrameworks.get_hipaa_requirements()
        
        assert "Administrative_Safeguards" in requirements
        assert "Physical_Safeguards" in requirements
        assert "Technical_Safeguards" in requirements
        assert "Privacy_Rule" in requirements
        
        # Check specific rules exist
        assert "164.308_a1" in requirements["Administrative_Safeguards"]
        assert "164.312_a1" in requirements["Technical_Safeguards"]

class TestControlKeywords:
    """Test the ControlKeywords class"""
    
    def test_soc2_keywords(self):
        """Test SOC2 keywords structure"""
        keywords = ControlKeywords.get_soc2_keywords()
        
        assert "CC6.1" in keywords
        assert isinstance(keywords["CC6.1"], list)
        assert len(keywords["CC6.1"]) > 0
        
        # Check specific keywords
        assert "access control" in keywords["CC6.1"]
        assert "encryption" in keywords["CC6.4"]
    
    def test_gdpr_keywords(self):
        """Test GDPR keywords structure"""
        keywords = ControlKeywords.get_gdpr_keywords()
        
        assert "Article_6" in keywords
        assert isinstance(keywords["Article_6"], list)
        assert "legal basis" in keywords["Article_6"]
    
    def test_hipaa_keywords(self):
        """Test HIPAA keywords structure"""
        keywords = ControlKeywords.get_hipaa_keywords()
        
        assert "164.308_a1" in keywords
        assert isinstance(keywords["164.308_a1"], list)
        assert "security officer" in keywords["164.308_a1"]

class TestEndToEnd:
    """End-to-end integration tests"""
    
    def test_cli_functionality(self):
        """Test CLI can process sample policies"""
        from cli import get_sample_policy
        
        for framework in ["SOC2", "GDPR", "HIPAA"]:
            sample = get_sample_policy(framework)
            assert len(sample) > 100  # Should be substantial
            assert framework.lower() in sample.lower() or "policy" in sample.lower()
    
    def test_json_schema_compliance(self):
        """Test that all outputs match expected JSON schema"""
        analyzer = PolicyAnalyzer()
        
        test_policy = "Basic security policy with access controls and encryption."
        
        for framework in ["SOC2", "GDPR", "HIPAA"]:
            result = analyzer.analyze_policy(test_policy, framework)
            
            # Check required fields
            required_fields = [
                "framework", "risk_score", "risk_level", 
                "missing_controls", "critical_gaps", 
                "recommendations", "audit_readiness"
            ]
            
            for field in required_fields:
                assert field in result, f"Missing required field: {field}"
            
            # Check field types and values
            assert isinstance(result["framework"], str)
            assert result["framework"] in ["SOC2", "GDPR", "HIPAA"]
            
            assert isinstance(result["risk_score"], int)
            assert 0 <= result["risk_score"] <= 100
            
            assert result["risk_level"] in ["Low", "Medium", "High"]
            assert result["audit_readiness"] in ["Ready", "Not Ready"]
            
            assert isinstance(result["missing_controls"], list)
            assert isinstance(result["critical_gaps"], list)
            assert isinstance(result["recommendations"], list)
            
            # Check critical_gaps structure
            for gap in result["critical_gaps"]:
                assert "control" in gap
                assert "issue" in gap
                assert isinstance(gap["control"], str)
                assert isinstance(gap["issue"], str)

if __name__ == "__main__":
    # Run tests
    pytest.main([__file__, "-v"])