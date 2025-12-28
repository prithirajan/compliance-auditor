# Compliance Auditor - Usage & Testing Guide

## How to Use the Compliance Auditor

### 1. Quick Setup & Test

```bash
# Navigate to the project
cd ComplianceAuditor

# Run the interactive demo (recommended first step)
python demo.py

# Run quick start guide
python quickstart.py
```

### 2. Command Line Interface (CLI) Usage

#### Basic Commands:
```bash
# Test with sample policy
python cli.py --framework SOC2 --sample --pretty

# Analyze a specific file
python cli.py --framework GDPR --file samples/gdpr_comprehensive_policy.txt --pretty

# Analyze text directly
python cli.py --framework HIPAA --text "Our healthcare security policy includes user authentication and audit logging." --pretty

# Save results to file
python cli.py --framework SOC2 --sample --output results.json
```

#### All Available Options:
```bash
python cli.py --help
```

### 3. Python Library Usage

```python
from analyzer import PolicyAnalyzer

# Initialize the analyzer
analyzer = PolicyAnalyzer()

# Analyze a policy
policy_text = """
Information Security Policy
- Multi-factor authentication required
- Encryption for data at rest and in transit
- Regular security training for all employees
"""

result = analyzer.analyze_policy(policy_text, "SOC2")

# Display results
print(f"Framework: {result['framework']}")
print(f"Risk Score: {result['risk_score']}/100")
print(f"Risk Level: {result['risk_level']}")
print(f"Audit Ready: {result['audit_readiness']}")
print(f"Missing Controls: {len(result['missing_controls'])}")
```

### 4. REST API Usage

#### Start the API Server:
```bash
python api.py
```
The API will be available at: `http://localhost:8000`  
Interactive documentation: `http://localhost:8000/docs`

#### API Endpoints:
```bash
# Health check
curl http://localhost:8000/health

# List supported frameworks
curl http://localhost:8000/frameworks

# Analyze policy text
curl -X POST "http://localhost:8000/analyze" \
     -H "Content-Type: application/json" \
     -d '{"policy_text":"Security policy with access controls","framework":"SOC2"}'

# Sample analysis
curl http://localhost:8000/analyze/sample/SOC2
```

### 5. Testing the System

#### Run All Tests:
```bash
python test_compliance.py
```

#### Run Specific Test Categories:
```python
# Test the analyzer
python -c "
from test_compliance import TestPolicyAnalyzer
test = TestPolicyAnalyzer()
test.setup_method()
test.test_soc2_comprehensive_policy()
print('SOC2 test passed!')
"

# Test frameworks
python -c "
from test_compliance import TestComplianceFrameworks
test = TestComplianceFrameworks()
test.test_soc2_controls()
print('Framework test passed!')
"
```

## Sample Test Cases

### Test 1: Minimal Policy (High Risk)
```python
policy = "We use passwords to protect our systems."
# Expected: High risk, many missing controls
```

### Test 2: Comprehensive Policy (Lower Risk)
```python
policy = """
Enterprise Security Policy:
- Multi-factor authentication required for all users
- AES-256 encryption for data at rest and TLS 1.3 for transit
- 24/7 security monitoring with SIEM
- Incident response team available
- Regular vulnerability assessments
- Business continuity plan tested quarterly
"""
# Expected: Medium/Low risk, fewer missing controls
```

### Test 3: Framework-Specific Testing
```bash
# SOC2 Analysis
python cli.py --framework SOC2 --file samples/soc2_comprehensive_policy.txt --pretty

# GDPR Analysis  
python cli.py --framework GDPR --file samples/gdpr_comprehensive_policy.txt --pretty

# HIPAA Analysis
python cli.py --framework HIPAA --file samples/hipaa_comprehensive_policy.txt --pretty
```

## Expected Outputs

### JSON Response Format:
```json
{
  "framework": "SOC2",
  "risk_score": 45,
  "risk_level": "Medium", 
  "missing_controls": [
    "CC7.3: Incident response procedures",
    "CC10.1: Privacy notice and consent"
  ],
  "critical_gaps": [
    {
      "control": "CC6.1",
      "issue": "Missing logical and physical access controls"
    }
  ],
  "recommendations": [
    "Implement multi-factor authentication",
    "Establish formal incident response procedures"
  ],
  "audit_readiness": "Ready"
}
```

### Risk Scoring:
- **0-30**: Low Risk (Good compliance coverage)
- **31-70**: Medium Risk (Some gaps need attention)  
- **71-100**: High Risk (Significant compliance gaps)

### Audit Readiness:
- **Ready**: ≤70 risk score, no critical gaps, <30% missing controls
- **Not Ready**: >70 risk score, critical gaps present, or >30% missing controls

## Troubleshooting

### Common Issues:

1. **Import Errors**: Ensure you're in the correct directory
2. **Missing Dependencies**: Run `pip install -r requirements.txt`
3. **JSON Output**: Use `--pretty` flag for readable formatting
4. **API Issues**: Check if port 8000 is available

### Quick Verification:
```bash
# Verify installation
python -c "from analyzer import PolicyAnalyzer; print('Import successful!')"

# Test basic functionality
python -c "
from analyzer import PolicyAnalyzer
analyzer = PolicyAnalyzer()
result = analyzer.analyze_policy('Basic security policy', 'SOC2')
print(f'Test successful! Risk score: {result[\"risk_score\"]}')
"
```

## Performance Notes

- Analysis typically completes in <1 second
- Larger policy documents (>10KB) may take 2-3 seconds
- API responses are usually <500ms
- Framework coverage varies by policy comprehensiveness

This guide covers all the main ways to use and test the Compliance Auditor system!