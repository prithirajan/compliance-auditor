"""
Compliance Framework Definitions for SOC2, GDPR, and HIPAA
"""
from typing import Dict, List, Any

class ComplianceFrameworks:
    """Defines compliance requirements for each framework"""
    
    @staticmethod
    def get_soc2_controls() -> Dict[str, Any]:
        """SOC2 Type II Trust Services Criteria"""
        return {
            "Security": {
                "CC6.1": "Logical and physical access controls",
                "CC6.2": "System access authorization",
                "CC6.3": "Network security controls",
                "CC6.4": "Data protection in transit and at rest",
                "CC6.5": "System access restriction and monitoring",
                "CC6.6": "System vulnerability management",
                "CC6.7": "System backup and recovery",
                "CC6.8": "System disposal and decommissioning"
            },
            "Availability": {
                "CC7.1": "System capacity planning and monitoring",
                "CC7.2": "System monitoring and alerting",
                "CC7.3": "Incident response procedures",
                "CC7.4": "Business continuity planning"
            },
            "Processing_Integrity": {
                "CC8.1": "System input authorization and completeness",
                "CC8.2": "System processing authorization and accuracy"
            },
            "Confidentiality": {
                "CC9.1": "Confidentiality policies and procedures",
                "CC9.2": "Confidentiality agreement management"
            },
            "Privacy": {
                "CC10.1": "Privacy notice and consent",
                "CC10.2": "Personal data collection and processing",
                "CC10.3": "Personal data access and correction",
                "CC10.4": "Personal data retention and disposal"
            }
        }
    
    @staticmethod
    def get_gdpr_requirements() -> Dict[str, Any]:
        """GDPR Articles and Requirements"""
        return {
            "Lawfulness_of_Processing": {
                "Article_6": "Legal basis for processing personal data",
                "Article_7": "Conditions for consent",
                "Article_8": "Conditions for child consent"
            },
            "Data_Subject_Rights": {
                "Article_15": "Right of access by the data subject",
                "Article_16": "Right to rectification",
                "Article_17": "Right to erasure (right to be forgotten)",
                "Article_18": "Right to restriction of processing",
                "Article_20": "Right to data portability",
                "Article_21": "Right to object"
            },
            "Data_Protection_by_Design": {
                "Article_25": "Data protection by design and by default",
                "Article_32": "Security of processing",
                "Article_33": "Notification of personal data breach",
                "Article_34": "Communication of breach to data subject"
            },
            "Accountability": {
                "Article_5": "Principles relating to processing",
                "Article_13": "Information to be provided (direct collection)",
                "Article_14": "Information to be provided (indirect collection)",
                "Article_30": "Records of processing activities"
            },
            "International_Transfers": {
                "Article_44": "General principle for transfers",
                "Article_45": "Transfers based on adequacy decision",
                "Article_46": "Transfers subject to appropriate safeguards"
            }
        }
    
    @staticmethod
    def get_hipaa_requirements() -> Dict[str, Any]:
        """HIPAA Security and Privacy Rules"""
        return {
            "Administrative_Safeguards": {
                "164.308_a1": "Security Officer designation",
                "164.308_a2": "Assigned security responsibilities",
                "164.308_a3": "Workforce training and access management",
                "164.308_a4": "Information access management procedures",
                "164.308_a5": "Security awareness and training program",
                "164.308_a6": "Security incident procedures",
                "164.308_a7": "Contingency plan",
                "164.308_a8": "Regular security evaluations"
            },
            "Physical_Safeguards": {
                "164.310_a1": "Facility access controls",
                "164.310_a2": "Workstation use restrictions",
                "164.310_d1": "Device and media controls"
            },
            "Technical_Safeguards": {
                "164.312_a1": "Access control (unique user identification)",
                "164.312_a2": "Access control (emergency access)",
                "164.312_b": "Audit controls",
                "164.312_c1": "Integrity controls",
                "164.312_c2": "Person or entity authentication",
                "164.312_e1": "Transmission security (integrity)",
                "164.312_e2": "Transmission security (encryption)"
            },
            "Privacy_Rule": {
                "164.502": "Uses and disclosures of PHI (general rules)",
                "164.506": "Uses and disclosures for treatment, payment, operations",
                "164.508": "Uses and disclosures requiring authorization",
                "164.510": "Uses and disclosures requiring opportunity to agree/object",
                "164.514": "De-identification of PHI"
            },
            "Breach_Notification": {
                "164.400": "Breach notification requirements",
                "164.404": "Notification to individuals",
                "164.406": "Notification to the media",
                "164.408": "Notification to the Secretary"
            }
        }

class ControlKeywords:
    """Keywords associated with each compliance control for text analysis"""
    
    @staticmethod
    def get_soc2_keywords() -> Dict[str, List[str]]:
        return {
            "CC6.1": ["access control", "authentication", "authorization", "physical security", "logical access"],
            "CC6.2": ["user provisioning", "access approval", "role-based access", "privileged access"],
            "CC6.3": ["firewall", "network segmentation", "intrusion detection", "network monitoring"],
            "CC6.4": ["encryption", "data at rest", "data in transit", "TLS", "SSL"],
            "CC6.5": ["access monitoring", "access logs", "session management", "access review"],
            "CC6.6": ["vulnerability assessment", "patch management", "security updates", "penetration testing"],
            "CC6.7": ["backup procedures", "disaster recovery", "data recovery", "backup testing"],
            "CC6.8": ["data disposal", "asset disposal", "secure deletion", "decommissioning"],
            "CC7.1": ["capacity planning", "performance monitoring", "resource allocation"],
            "CC7.2": ["system monitoring", "alerting", "incident detection", "monitoring tools"],
            "CC7.3": ["incident response", "incident handling", "response procedures"],
            "CC7.4": ["business continuity", "continuity planning", "disaster recovery plan"],
            "CC8.1": ["input validation", "data validation", "input controls"],
            "CC8.2": ["processing controls", "data integrity", "processing accuracy"],
            "CC9.1": ["confidentiality policy", "data classification", "confidential information"],
            "CC9.2": ["confidentiality agreement", "NDA", "non-disclosure"],
            "CC10.1": ["privacy notice", "consent", "privacy policy"],
            "CC10.2": ["data collection", "personal data", "data processing"],
            "CC10.3": ["data access", "data correction", "data subject rights"],
            "CC10.4": ["data retention", "data disposal", "retention policy"]
        }
    
    @staticmethod
    def get_gdpr_keywords() -> Dict[str, List[str]]:
        return {
            "Article_6": ["legal basis", "lawful processing", "legitimate interest", "consent"],
            "Article_7": ["consent conditions", "withdrawal of consent", "freely given consent"],
            "Article_15": ["right of access", "data subject access", "access request"],
            "Article_16": ["right to rectification", "data correction", "inaccurate data"],
            "Article_17": ["right to erasure", "right to be forgotten", "data deletion"],
            "Article_18": ["restriction of processing", "processing limitation"],
            "Article_20": ["data portability", "data export", "data transfer"],
            "Article_21": ["right to object", "opt-out", "objection to processing"],
            "Article_25": ["privacy by design", "data protection by design", "privacy by default"],
            "Article_30": ["records of processing", "processing activities", "data inventory"],
            "Article_32": ["security measures", "technical measures", "organizational measures"],
            "Article_33": ["breach notification", "supervisory authority", "72 hours"],
            "Article_34": ["data subject notification", "breach communication"]
        }
    
    @staticmethod
    def get_hipaa_keywords() -> Dict[str, List[str]]:
        return {
            "164.308_a1": ["security officer", "HIPAA officer", "security official"],
            "164.308_a2": ["security responsibilities", "workforce security", "access management"],
            "164.308_a3": ["workforce training", "HIPAA training", "security training"],
            "164.308_a4": ["information access", "access procedures", "access authorization"],
            "164.308_a5": ["security awareness", "training program", "security education"],
            "164.308_a6": ["incident procedures", "security incidents", "incident response"],
            "164.308_a7": ["contingency plan", "disaster recovery", "emergency procedures"],
            "164.308_a8": ["security evaluations", "periodic reviews", "security assessments"],
            "164.310_a1": ["facility access", "physical access", "facility controls"],
            "164.310_a2": ["workstation controls", "workstation security", "computer access"],
            "164.310_d1": ["media controls", "device controls", "hardware security"],
            "164.312_a1": ["unique user identification", "user ID", "access control"],
            "164.312_a2": ["emergency access", "break glass", "emergency procedures"],
            "164.312_b": ["audit controls", "audit logs", "access logging"],
            "164.312_c1": ["data integrity", "PHI integrity", "alteration protection"],
            "164.312_c2": ["authentication", "user authentication", "identity verification"],
            "164.312_e1": ["transmission integrity", "data transmission", "communication security"],
            "164.312_e2": ["transmission encryption", "end-to-end encryption", "secure transmission"],
            "164.502": ["PHI uses", "PHI disclosures", "minimum necessary"],
            "164.506": ["treatment payment operations", "TPO", "healthcare operations"],
            "164.508": ["authorization required", "patient authorization", "written authorization"],
            "164.514": ["de-identification", "safe harbor", "statistical method"],
            "164.400": ["breach definition", "unsecured PHI", "breach assessment"],
            "164.404": ["individual notification", "breach notice", "patient notification"]
        }