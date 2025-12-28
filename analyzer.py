"""
Policy Analysis Engine for Compliance Auditing
"""
import re
import json
from typing import Dict, List, Tuple, Any, Optional
from dataclasses import dataclass
from frameworks import ComplianceFrameworks, ControlKeywords

@dataclass
class ComplianceResult:
    """Structured compliance analysis result"""
    framework: str
    risk_score: int
    risk_level: str
    missing_controls: List[str]
    critical_gaps: List[Dict[str, str]]
    recommendations: List[str]
    audit_readiness: str

class PolicyAnalyzer:
    """Main policy analysis engine"""
    
    def __init__(self):
        self.frameworks = ComplianceFrameworks()
        self.keywords = ControlKeywords()
        
    def analyze_policy(self, policy_text: str, framework: str) -> Dict[str, Any]:
        """
        Analyze policy text against specified compliance framework
        
        Args:
            policy_text: The company policy text to analyze
            framework: One of "SOC2", "GDPR", or "HIPAA"
            
        Returns:
            Structured JSON response with compliance analysis
        """
        if not policy_text or not policy_text.strip():
            return self._create_error_response("Policy text cannot be empty", framework)
            
        framework = framework.upper()
        if framework not in ["SOC2", "GDPR", "HIPAA"]:
            return self._create_error_response("Framework must be SOC2, GDPR, or HIPAA", framework)
        
        # Clean and normalize policy text
        clean_text = self._clean_text(policy_text)
        
        # Get framework-specific analysis
        if framework == "SOC2":
            result = self._analyze_soc2(clean_text)
        elif framework == "GDPR":
            result = self._analyze_gdpr(clean_text)
        else:  # HIPAA
            result = self._analyze_hipaa(clean_text)
        
        # Calculate overall risk and readiness
        result.risk_score = self._calculate_risk_score(result)
        result.risk_level = self._determine_risk_level(result.risk_score)
        result.audit_readiness = self._determine_audit_readiness(result)
        
        return self._format_response(result)
    
    def _clean_text(self, text: str) -> str:
        """Clean and normalize policy text for analysis"""
        # Convert to lowercase for keyword matching
        text = text.lower()
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        # Remove special characters that might interfere with analysis
        text = re.sub(r'[^\w\s\-\.]', ' ', text)
        return text.strip()
    
    def _analyze_soc2(self, policy_text: str) -> ComplianceResult:
        """Analyze policy against SOC2 Trust Services Criteria"""
        controls = self.frameworks.get_soc2_controls()
        keywords = self.keywords.get_soc2_keywords()
        
        missing_controls = []
        critical_gaps = []
        recommendations = []
        
        # Check each control category
        for category, category_controls in controls.items():
            for control_id, control_desc in category_controls.items():
                if not self._check_control_coverage(policy_text, control_id, keywords):
                    missing_controls.append(f"{control_id}: {control_desc}")
                    
                    # Determine if this is a critical gap
                    if self._is_critical_soc2_control(control_id):
                        critical_gaps.append({
                            "control": control_id,
                            "issue": f"Missing {control_desc.lower()} requirements"
                        })
                    
                    recommendations.append(self._get_soc2_recommendation(control_id))
        
        return ComplianceResult(
            framework="SOC2",
            risk_score=0,  # Will be calculated later
            risk_level="",  # Will be determined later
            missing_controls=missing_controls,
            critical_gaps=critical_gaps,
            recommendations=list(set(recommendations)),  # Remove duplicates
            audit_readiness=""  # Will be determined later
        )
    
    def _analyze_gdpr(self, policy_text: str) -> ComplianceResult:
        """Analyze policy against GDPR requirements"""
        requirements = self.frameworks.get_gdpr_requirements()
        keywords = self.keywords.get_gdpr_keywords()
        
        missing_controls = []
        critical_gaps = []
        recommendations = []
        
        # Check each requirement category
        for category, category_requirements in requirements.items():
            for article, requirement_desc in category_requirements.items():
                if not self._check_control_coverage(policy_text, article, keywords):
                    missing_controls.append(f"{article}: {requirement_desc}")
                    
                    # Determine if this is a critical gap
                    if self._is_critical_gdpr_article(article):
                        critical_gaps.append({
                            "control": article,
                            "issue": f"Missing {requirement_desc.lower()} compliance"
                        })
                    
                    recommendations.append(self._get_gdpr_recommendation(article))
        
        return ComplianceResult(
            framework="GDPR",
            risk_score=0,
            risk_level="",
            missing_controls=missing_controls,
            critical_gaps=critical_gaps,
            recommendations=list(set(recommendations)),
            audit_readiness=""
        )
    
    def _analyze_hipaa(self, policy_text: str) -> ComplianceResult:
        """Analyze policy against HIPAA Security and Privacy Rules"""
        requirements = self.frameworks.get_hipaa_requirements()
        keywords = self.keywords.get_hipaa_keywords()
        
        missing_controls = []
        critical_gaps = []
        recommendations = []
        
        # Check each requirement category
        for category, category_requirements in requirements.items():
            for rule_id, requirement_desc in category_requirements.items():
                if not self._check_control_coverage(policy_text, rule_id, keywords):
                    missing_controls.append(f"{rule_id}: {requirement_desc}")
                    
                    # Determine if this is a critical gap
                    if self._is_critical_hipaa_rule(rule_id):
                        critical_gaps.append({
                            "control": rule_id,
                            "issue": f"Missing {requirement_desc.lower()} implementation"
                        })
                    
                    recommendations.append(self._get_hipaa_recommendation(rule_id))
        
        return ComplianceResult(
            framework="HIPAA",
            risk_score=0,
            risk_level="",
            missing_controls=missing_controls,
            critical_gaps=critical_gaps,
            recommendations=list(set(recommendations)),
            audit_readiness=""
        )
    
    def _check_control_coverage(self, policy_text: str, control_id: str, keywords_dict: Dict[str, List[str]]) -> bool:
        """Check if policy text covers a specific control based on keywords"""
        if control_id not in keywords_dict:
            return False
        
        control_keywords = keywords_dict[control_id]
        matches_found = 0
        
        for keyword in control_keywords:
            if keyword.lower() in policy_text:
                matches_found += 1
        
        # Require at least 30% of keywords to be present for coverage
        threshold = max(1, len(control_keywords) * 0.3)
        return matches_found >= threshold
    
    def _is_critical_soc2_control(self, control_id: str) -> bool:
        """Determine if SOC2 control is critical"""
        critical_controls = [
            "CC6.1", "CC6.2", "CC6.4", "CC6.7",  # Security essentials
            "CC7.3", "CC7.4",  # Availability essentials
            "CC10.1", "CC10.2"  # Privacy essentials
        ]
        return control_id in critical_controls
    
    def _is_critical_gdpr_article(self, article: str) -> bool:
        """Determine if GDPR article is critical"""
        critical_articles = [
            "Article_6", "Article_15", "Article_17",  # Core rights
            "Article_25", "Article_30", "Article_32", "Article_33"  # Core obligations
        ]
        return article in critical_articles
    
    def _is_critical_hipaa_rule(self, rule_id: str) -> bool:
        """Determine if HIPAA rule is critical"""
        critical_rules = [
            "164.308_a1", "164.308_a3", "164.308_a6",  # Admin essentials
            "164.310_a1", "164.310_d1",  # Physical essentials
            "164.312_a1", "164.312_b", "164.312_e2",  # Technical essentials
            "164.502", "164.400"  # Privacy and breach essentials
        ]
        return rule_id in critical_rules
    
    def _get_soc2_recommendation(self, control_id: str) -> str:
        """Get specific recommendation for SOC2 control"""
        recommendations = {
            "CC6.1": "Implement multi-factor authentication and role-based access controls",
            "CC6.2": "Establish formal user provisioning and access review procedures",
            "CC6.3": "Deploy network firewalls and intrusion detection systems",
            "CC6.4": "Implement encryption for data at rest and in transit (AES-256, TLS 1.2+)",
            "CC6.5": "Deploy access monitoring and regular access reviews",
            "CC6.6": "Establish vulnerability management and patch management procedures",
            "CC6.7": "Implement automated backup procedures with regular restore testing",
            "CC6.8": "Create secure disposal procedures for systems and data",
            "CC7.1": "Implement capacity planning and performance monitoring",
            "CC7.2": "Deploy comprehensive system monitoring and alerting",
            "CC7.3": "Establish formal incident response procedures and team",
            "CC7.4": "Create and test business continuity and disaster recovery plans",
            "CC8.1": "Implement input validation and data integrity controls",
            "CC8.2": "Establish processing controls and accuracy verification",
            "CC9.1": "Create confidentiality policies and data classification scheme",
            "CC9.2": "Implement confidentiality agreements for all personnel",
            "CC10.1": "Create comprehensive privacy notice and consent mechanisms",
            "CC10.2": "Establish personal data inventory and processing procedures",
            "CC10.3": "Implement data subject access and correction procedures",
            "CC10.4": "Create data retention and secure disposal policies"
        }
        return recommendations.get(control_id, f"Address {control_id} requirements per SOC2 framework")
    
    def _get_gdpr_recommendation(self, article: str) -> str:
        """Get specific recommendation for GDPR article"""
        recommendations = {
            "Article_6": "Document legal basis for all personal data processing activities",
            "Article_7": "Implement granular consent management with withdrawal mechanisms",
            "Article_15": "Create automated data subject access request handling system",
            "Article_16": "Implement data correction procedures and update mechanisms",
            "Article_17": "Create secure data deletion procedures and systems",
            "Article_18": "Implement processing restriction mechanisms",
            "Article_20": "Create data portability export functionality",
            "Article_21": "Implement opt-out mechanisms for data processing",
            "Article_25": "Integrate privacy by design into system development lifecycle",
            "Article_30": "Maintain comprehensive records of processing activities",
            "Article_32": "Implement technical and organizational security measures",
            "Article_33": "Create breach notification procedures (72-hour timeline)",
            "Article_34": "Implement data subject breach notification procedures"
        }
        return recommendations.get(article, f"Address {article} requirements per GDPR")
    
    def _get_hipaa_recommendation(self, rule_id: str) -> str:
        """Get specific recommendation for HIPAA rule"""
        recommendations = {
            "164.308_a1": "Designate a HIPAA Security Officer with defined responsibilities",
            "164.308_a2": "Assign security responsibilities to workforce members",
            "164.308_a3": "Implement comprehensive HIPAA workforce training program",
            "164.308_a4": "Create information access management procedures",
            "164.308_a5": "Establish security awareness and training program",
            "164.308_a6": "Create security incident procedures and response team",
            "164.308_a7": "Develop contingency plan for PHI access during emergencies",
            "164.308_a8": "Conduct periodic security evaluations and assessments",
            "164.310_a1": "Implement physical facility access controls",
            "164.310_a2": "Create workstation use and access restrictions",
            "164.310_d1": "Implement device and media controls for PHI",
            "164.312_a1": "Assign unique user identification for PHI access",
            "164.312_a2": "Create emergency access procedures for PHI",
            "164.312_b": "Implement audit controls and logging for PHI access",
            "164.312_c1": "Implement PHI integrity controls",
            "164.312_c2": "Implement person or entity authentication",
            "164.312_e1": "Implement transmission integrity controls",
            "164.312_e2": "Implement transmission encryption (end-to-end)",
            "164.502": "Create policies for PHI uses and disclosures",
            "164.506": "Document treatment, payment, and operations procedures",
            "164.508": "Create authorization procedures for PHI disclosures",
            "164.514": "Implement PHI de-identification procedures",
            "164.400": "Create breach assessment and notification procedures",
            "164.404": "Implement individual breach notification procedures"
        }
        return recommendations.get(rule_id, f"Address {rule_id} requirements per HIPAA")
    
    def _calculate_risk_score(self, result: ComplianceResult) -> int:
        """Calculate numeric risk score (0-100)"""
        # Base risk calculation
        total_possible_controls = self._get_total_controls(result.framework)
        missing_count = len(result.missing_controls)
        critical_count = len(result.critical_gaps)
        
        if total_possible_controls == 0:
            return 0
        
        # Calculate base risk from missing controls
        base_risk = (missing_count / total_possible_controls) * 100
        
        # Add critical gap penalty (up to 50 additional points)
        critical_penalty = min(50, critical_count * 15)
        
        # Total risk score (capped at 100)
        risk_score = min(100, int(base_risk + critical_penalty))
        
        return risk_score
    
    def _get_total_controls(self, framework: str) -> int:
        """Get total number of controls for a framework"""
        if framework == "SOC2":
            controls = self.frameworks.get_soc2_controls()
            return sum(len(category) for category in controls.values())
        elif framework == "GDPR":
            requirements = self.frameworks.get_gdpr_requirements()
            return sum(len(category) for category in requirements.values())
        elif framework == "HIPAA":
            requirements = self.frameworks.get_hipaa_requirements()
            return sum(len(category) for category in requirements.values())
        return 0
    
    def _determine_risk_level(self, risk_score: int) -> str:
        """Determine risk level based on score"""
        if risk_score <= 30:
            return "Low"
        elif risk_score <= 70:
            return "Medium"
        else:
            return "High"
    
    def _determine_audit_readiness(self, result: ComplianceResult) -> str:
        """Determine audit readiness based on analysis"""
        # Not ready if there are critical gaps or high risk
        if result.critical_gaps or result.risk_score > 70:
            return "Not Ready"
        
        # Not ready if too many missing controls
        if len(result.missing_controls) > self._get_total_controls(result.framework) * 0.3:
            return "Not Ready"
        
        return "Ready"
    
    def _format_response(self, result: ComplianceResult) -> Dict[str, Any]:
        """Format result as JSON response"""
        return {
            "framework": result.framework,
            "risk_score": result.risk_score,
            "risk_level": result.risk_level,
            "missing_controls": result.missing_controls,
            "critical_gaps": result.critical_gaps,
            "recommendations": result.recommendations,
            "audit_readiness": result.audit_readiness
        }
    
    def _create_error_response(self, error_message: str, framework: str = "Unknown") -> Dict[str, Any]:
        """Create error response in standard format"""
        return {
            "framework": framework,
            "risk_score": 100,
            "risk_level": "High",
            "missing_controls": [],
            "critical_gaps": [{"control": "INPUT_ERROR", "issue": error_message}],
            "recommendations": [f"Fix input error: {error_message}"],
            "audit_readiness": "Not Ready"
        }

# CLI function for command-line usage
def analyze_from_cli():
    """Command-line interface for policy analysis"""
    import sys
    
    if len(sys.argv) != 3:
        print("Usage: python analyzer.py <framework> <policy_file>")
        print("Framework: SOC2, GDPR, or HIPAA")
        sys.exit(1)
    
    framework = sys.argv[1].upper()
    policy_file = sys.argv[2]
    
    try:
        with open(policy_file, 'r', encoding='utf-8') as f:
            policy_text = f.read()
        
        analyzer = PolicyAnalyzer()
        result = analyzer.analyze_policy(policy_text, framework)
        
        print(json.dumps(result, indent=2))
        
    except FileNotFoundError:
        print(f"Error: Policy file '{policy_file}' not found")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    analyze_from_cli()