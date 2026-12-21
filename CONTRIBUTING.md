# Contributing to Jet Engine Fault Detection

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing.

## Code of Conduct

- Be respectful and inclusive
- Focus on the code, not the person
- Help others learn and grow

## Getting Started

1. **Fork the repository**
   ```bash
   git clone https://github.com/yourusername/Jet-Engine-Fault-Pred.git
   cd Jet-Engine-Fault-Pred
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install development dependencies**
   ```bash
   pip install -r requirements.txt
   pip install -e .
   ```

## Development Workflow

### 1. Create a Feature Branch
```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

### 2. Make Your Changes

**Code Style:**
- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- Use `black` for formatting
- Use `isort` for import sorting
- Use `flake8` for linting

**Before committing:**
```bash
# Format code
black src/ tests/

# Sort imports
isort src/ tests/

# Check linting
flake8 src/ tests/

# Run tests
pytest tests/ -v --cov=src
```

### 3. Write Tests

- Add tests for new features
- Ensure existing tests still pass
- Aim for >85% code coverage

```bash
pytest tests/ -v --cov=src --cov-report=html
```

### 4. Update Documentation

- Update README.md if adding features
- Add docstrings to functions
- Include examples in docstrings

### 5. Commit Your Changes

```bash
git add .
git commit -m "type: brief description

Detailed explanation of changes if needed.

- Bullet point for specific changes
- Another bullet point
"
```

**Commit types:**
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation update
- `test:` Test addition/modification
- `refactor:` Code refactoring
- `perf:` Performance improvement
- `chore:` Maintenance tasks

### 6. Push and Create Pull Request

```bash
git push origin feature/your-feature-name
```

Then open a PR on GitHub with:
- Clear title summarizing changes
- Description of what and why
- Reference to any related issues
- Screenshots/examples if applicable

## Testing Guidelines

### Unit Tests
```bash
# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_predictor.py -v

# Run with coverage
pytest tests/ --cov=src --cov-report=term-missing
```

### Integration Tests
```bash
# Start API
python -m src.api &

# Test endpoints
curl http://localhost:8000/health
curl http://localhost:8000/docs
```

### Manual Testing
```bash
# Test Streamlit app
streamlit run app.py

# Test API
python -c "
import requests
response = requests.post('http://localhost:8000/predict', json={
    'vibration_amplitude': 5.2,
    'rms_vibration': 2.1,
    # ... other fields
})
print(response.json())
"
```

## Areas for Contribution

### Code
- [ ] API endpoint improvements
- [ ] Streamlit UI enhancements
- [ ] Model optimization
- [ ] Performance improvements
- [ ] Bug fixes

### Documentation
- [ ] API documentation
- [ ] Usage examples
- [ ] Architecture diagrams
- [ ] Deployment guides
- [ ] Troubleshooting guides

### Models
- [ ] Hyperparameter tuning
- [ ] New model architectures
- [ ] Model explainability (SHAP)
- [ ] Cross-validation strategies

### DevOps
- [ ] CI/CD pipeline
- [ ] Kubernetes manifests
- [ ] Monitoring/logging
- [ ] Performance benchmarking

## Pull Request Process

1. Update README.md if adding features
2. Add/update tests for new functionality
3. Ensure all tests pass
4. Code follows project style
5. PR description clearly explains changes
6. Link related issues

## Code Review

Reviews focus on:
- **Correctness**: Does the code work?
- **Style**: Does it follow conventions?
- **Testing**: Is it properly tested?
- **Documentation**: Is it documented?
- **Performance**: Are there concerns?
- **Security**: Are there vulnerabilities?

## Running the Full Test Suite

```bash
# Install test dependencies
pip install pytest pytest-cov black flake8 isort

# Format code
black src/ tests/
isort src/ tests/

# Check linting
flake8 src/ tests/

# Run tests with coverage
pytest tests/ -v --cov=src --cov-report=html

# View coverage report
open htmlcov/index.html  # macOS
xdg-open htmlcov/index.html  # Linux
start htmlcov/index.html  # Windows
```

## Documentation Style

### Docstrings
```python
def predict(self, data: pd.DataFrame) -> pd.DataFrame:
    """
    Make predictions on input data.
    
    Args:
        data: Input DataFrame with required features
        
    Returns:
        DataFrame with predictions and probabilities
        
    Raises:
        ValueError: If input data is invalid
        
    Example:
        >>> df = pd.read_csv('sensor_data.csv')
        >>> predictions = predictor.predict(df)
    """
```

### Comments
```python
# Focus on WHY, not WHAT
# Good
# Skip null values as they indicate sensor malfunction
df = df.dropna()

# Bad
# Drop na values
df = df.dropna()
```

## Reporting Issues

Include:
- Clear title summarizing issue
- Detailed description of problem
- Steps to reproduce
- Expected vs actual behavior
- Python version and OS
- Relevant code/logs
- Suggested fix (if any)

## Questions?

- Open a discussion on GitHub
- Check existing issues/PRs
- Read the documentation

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

**Thank you for contributing! 🚀**
