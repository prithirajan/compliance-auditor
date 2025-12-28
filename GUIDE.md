# Compliance Auditor

## Project Structure
```
ComplianceAuditor/
├── analyzer.py              # Core policy analysis engine
├── frameworks.py            # Compliance framework definitions
├── api.py                   # FastAPI REST service
├── cli.py                   # Command-line interface
├── demo.py                  # Demonstration and examples
├── test_compliance.py       # Comprehensive test suite
├── setup.py                 # Package installation script
├── requirements.txt         # Python dependencies
├── README.md               # Project documentation
├── samples/                # Sample policy files
│   ├── soc2_comprehensive_policy.txt
│   ├── gdpr_comprehensive_policy.txt
│   └── hipaa_comprehensive_policy.txt
└── __pycache__/            # Python cache files
```

## Installation & Setup

### Method 1: Direct Installation
```bash
cd ComplianceAuditor
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # Linux/Mac
pip install -r requirements.txt
```

### Method 2: Package Installation
```bash
pip install -e .           # Editable installation
# OR
python setup.py install    # Standard installation
```

## Usage Examples

### 1. Command Line Interface
```bash
# Sample analysis
python cli.py --framework SOC2 --sample --pretty

# Analyze policy file
python cli.py --framework GDPR --file policy.txt --output results.json

# Analyze text directly
python cli.py --framework HIPAA --text "Healthcare security policy..." --pretty
```

### 2. Python Library
```python
from analyzer import PolicyAnalyzer

analyzer = PolicyAnalyzer()
result = analyzer.analyze_policy(policy_text, "SOC2")
print(f"Risk Score: {result['risk_score']}/100")
print(f"Audit Ready: {result['audit_readiness']}")
```

### 3. REST API Server
```bash
# Start server
python api.py

# Test with curl
curl -X POST "http://localhost:8000/analyze" \
     -H "Content-Type: application/json" \
     -d '{"policy_text":"Security policy text","framework":"SOC2"}'
```

### 4. Demo Mode
```bash
python demo.py
```

## Features

✅ **Multi-Framework Support**: SOC2, GDPR, HIPAA  
✅ **Risk Assessment**: 0-100 scoring with Low/Medium/High levels  
✅ **Gap Analysis**: Identifies missing mandatory controls  
✅ **Actionable Recommendations**: Specific remediation steps  
✅ **Multiple Interfaces**: CLI, API, Python library  
✅ **Comprehensive Testing**: Full test suite included  
✅ **Sample Policies**: Example policies for each framework  

## Response Format

All analyses return structured JSON:
```json
{
  "framework": "SOC2|GDPR|HIPAA",
  "risk_score": 45,
  "risk_level": "Low|Medium|High",
  "missing_controls": ["CC6.4: Data protection requirements"],
  "critical_gaps": [
    {"control": "CC6.1", "issue": "Missing access controls"}
  ],
  "recommendations": ["Implement multi-factor authentication"],
  "audit_readiness": "Ready|Not Ready"
}
```

## Testing

```bash
# Run all tests
python -m pytest test_compliance.py -v

# Run specific test category
python -m pytest test_compliance.py::TestPolicyAnalyzer -v

# Test with coverage (if coverage installed)
python -m pytest test_compliance.py --cov=.
```

## Development

The project follows these principles:
- **Strict Analysis**: Only flags issues reasonably inferred from text
- **Framework Accuracy**: Uses official control definitions
- **Practical Recommendations**: Actionable, specific guidance
- **JSON Schema Compliance**: Consistent, validated output format

## License

MIT License - See LICENSE file for details

## Support

- Review demo.py for usage examples
- Check test_compliance.py for detailed test cases  
- API documentation available at `/docs` endpoint
- Ensure policies use clear, compliance-specific language