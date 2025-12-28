# Compliance Auditor

Professional compliance auditor specializing in SOC2, GDPR, and HIPAA policy analysis.

## Overview

This tool analyzes company policy documents against compliance frameworks and returns structured JSON responses with:
- Risk scores (0-100) and risk levels (Low/Medium/High)
- Missing mandatory controls identification
- Critical compliance gaps with specific issues
- Actionable remediation recommendations
- Audit readiness assessment

## Supported Frameworks

- **SOC2 Type II**: Security, Availability, Processing Integrity, Confidentiality, Privacy
- **GDPR**: Data protection, subject rights, lawfulness of processing, accountability
- **HIPAA**: Administrative, Physical, Technical safeguards, Privacy Rule, Breach Notification

## Installation

```bash
cd ComplianceAuditor
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

### Command Line Usage

```bash
# Analyze a policy file
python cli.py --framework SOC2 --file policy.txt --pretty

# Analyze text directly
python cli.py --framework GDPR --text "Our privacy policy..." --output results.json

# Run sample analysis
python cli.py --framework HIPAA --sample --pretty
```

### API Usage

```bash
# Start the API server
python api.py

# The API will be available at http://localhost:8000
# Interactive documentation at http://localhost:8000/docs
```

### Python Library Usage

```python
from analyzer import PolicyAnalyzer

analyzer = PolicyAnalyzer()
result = analyzer.analyze_policy(policy_text, "SOC2")
print(result)
```

## API Endpoints

- `POST /analyze` - Analyze policy text
- `POST /analyze-file` - Analyze uploaded policy file
- `GET /analyze/sample/{framework}` - Get sample analysis
- `GET /frameworks` - List supported frameworks
- `GET /health` - Health check

## Response Schema

All analyses return structured JSON with this schema:

```json
{
  "framework": "<SOC2 | GDPR | HIPAA>",
  "risk_score": 85,
  "risk_level": "<Low | Medium | High>",
  "missing_controls": [
    "CC6.4: Data protection in transit and at rest",
    "CC7.3: Incident response procedures"
  ],
  "critical_gaps": [
    {
      "control": "CC6.1",
      "issue": "Missing logical and physical access controls requirements"
    }
  ],
  "recommendations": [
    "Implement multi-factor authentication and role-based access controls",
    "Establish formal incident response procedures and team"
  ],
  "audit_readiness": "<Ready | Not Ready>"
}
```

## Compliance Frameworks

### SOC2 Type II
- **Security**: Access controls, network security, data protection
- **Availability**: System monitoring, incident response, business continuity
- **Processing Integrity**: Input validation, processing controls
- **Confidentiality**: Data classification, confidentiality agreements
- **Privacy**: Privacy notices, data subject rights, retention policies

### GDPR
- **Lawfulness of Processing**: Legal basis, consent management
- **Data Subject Rights**: Access, rectification, erasure, portability
- **Data Protection by Design**: Privacy by design, security measures
- **Accountability**: Processing records, impact assessments
- **International Transfers**: Adequacy decisions, safeguards

### HIPAA
- **Administrative Safeguards**: Security officer, workforce training
- **Physical Safeguards**: Facility access, workstation controls
- **Technical Safeguards**: Access control, audit controls, encryption
- **Privacy Rule**: PHI uses/disclosures, minimum necessary
- **Breach Notification**: Breach assessment, notification requirements

## Risk Scoring

Risk scores are calculated based on:
- **Missing Controls**: Percentage of framework controls not addressed
- **Critical Gaps**: Additional penalty for high-priority missing controls
- **Score Range**: 0-100 (higher = more risk)
- **Risk Levels**: Low (0-30), Medium (31-70), High (71-100)

## Audit Readiness

Factors determining audit readiness:
- No critical compliance gaps
- Risk score ≤ 70
- Missing controls ≤ 30% of total framework requirements

## Testing

```bash
# Run all tests
python -m pytest test_compliance.py -v

# Run specific test categories
python -m pytest test_compliance.py::TestPolicyAnalyzer -v
python -m pytest test_compliance.py::TestEndToEnd -v
```

## Examples

### SOC2 Analysis Example

Input policy:
```
Information Security Policy

Access Control: Multi-factor authentication required for all users.
Network Security: Enterprise firewalls protect network perimeter.
Data Protection: AES-256 encryption for data at rest and in transit.
```

Output:
```json
{
  "framework": "SOC2",
  "risk_score": 45,
  "risk_level": "Medium",
  "missing_controls": [
    "CC7.3: Incident response procedures",
    "CC6.7: System backup and recovery"
  ],
  "critical_gaps": [],
  "recommendations": [
    "Establish formal incident response procedures and team",
    "Implement automated backup procedures with regular restore testing"
  ],
  "audit_readiness": "Ready"
}
```

### GDPR Analysis Example

Input policy:
```
Privacy Policy

We collect personal data for business purposes.
Data is stored securely in our systems.
```

Output:
```json
{
  "framework": "GDPR",
  "risk_score": 85,
  "risk_level": "High",
  "missing_controls": [
    "Article_6: Legal basis for processing personal data",
    "Article_15: Right of access by the data subject",
    "Article_30: Records of processing activities"
  ],
  "critical_gaps": [
    {
      "control": "Article_6",
      "issue": "Missing legal basis for processing personal data compliance"
    }
  ],
  "recommendations": [
    "Document legal basis for all personal data processing activities",
    "Create automated data subject access request handling system"
  ],
  "audit_readiness": "Not Ready"
}
```

## Best Practices

1. **Comprehensive Policies**: Include all relevant control areas
2. **Specific Language**: Use framework-specific terminology
3. **Regular Updates**: Keep policies current with regulatory changes
4. **Documentation**: Maintain detailed implementation procedures
5. **Testing**: Regularly validate policy effectiveness

## Limitations

- Analysis is based on text keywords and patterns
- Does not verify actual implementation of stated policies
- Focuses on policy documentation, not operational compliance
- Requires human review for final compliance determination

## Support

For issues or questions:
- Review the test suite for usage examples
- Check API documentation at `/docs` endpoint
- Ensure policies use clear, specific compliance language

## License

This project is for educational and professional use in compliance auditing.