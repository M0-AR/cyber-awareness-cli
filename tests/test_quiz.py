#!/usr/bin/env python3
"""Basic tests for Cybersecurity Awareness Myth Buster."""

import sys
import json
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))


def test_scenarios_load():
    """Test that scenarios.json loads correctly."""
    scenarios_path = Path(__file__).parent.parent / "scenarios.json"
    assert scenarios_path.exists(), "scenarios.json not found"
    
    with open(scenarios_path, 'r') as f:
        data = json.load(f)
    
    assert 'metadata' in data, "Missing metadata"
    assert 'myths' in data, "Missing myths"
    assert len(data['myths']) == 8, f"Expected 8 myths, got {len(data['myths'])}"
    
    print("✓ Scenarios loaded correctly")
    return True


def test_myth_structure():
    """Test that each myth has required fields."""
    scenarios_path = Path(__file__).parent.parent / "scenarios.json"
    with open(scenarios_path, 'r') as f:
        data = json.load(f)
    
    required_fields = ['id', 'title', 'category', 'difficulty', 'scenario', 'question', 'options', 'learning_points']
    
    for myth in data['myths']:
        for field in required_fields:
            assert field in myth, f"Myth {myth.get('id', 'unknown')} missing field: {field}"
        
        # Check options structure
        assert len(myth['options']) == 3, f"Myth {myth['id']} should have 3 options"
        
        # Check at least one correct answer
        correct_count = sum(1 for opt in myth['options'] if opt.get('is_correct'))
        assert correct_count == 1, f"Myth {myth['id']} should have exactly 1 correct answer"
    
    print("✓ Myth structure validated")
    return True


def test_cli_import():
    """Test that CLI module can be imported."""
    try:
        from cyber_awareness.main import CyberAwarenessCLI
        cli = CyberAwarenessCLI()
        assert cli.scenarios is not None, "Scenarios not loaded"
        print("✓ CLI module imports correctly")
        return True
    except ImportError as e:
        print(f"✗ Import failed: {e}")
        return False


def test_answer_evaluation():
    """Test answer evaluation logic."""
    from cyber_awareness.main import CyberAwarenessCLI
    
    cli = CyberAwarenessCLI()
    myth = cli.scenarios['myths'][0]
    
    # Test correct answer
    correct_option = next(opt for opt in myth['options'] if opt['is_correct'])
    result = cli.evaluate_answer(correct_option['id'], myth['options'])
    assert result['is_correct'] == True, "Should mark correct answer"
    assert result['points'] == 10, "Should award 10 points"
    
    # Test wrong answer
    wrong_option = next(opt for opt in myth['options'] if not opt['is_correct'])
    result = cli.evaluate_answer(wrong_option['id'], myth['options'])
    assert result['is_correct'] == False, "Should mark wrong answer"
    assert result['points'] == 0, "Should award 0 points"
    
    print("✓ Answer evaluation works correctly")
    return True


def run_all_tests():
    """Run all tests."""
    print("Running tests...\n")
    
    tests = [
        test_scenarios_load,
        test_myth_structure,
        test_cli_import,
        test_answer_evaluation
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            if test():
                passed += 1
            else:
                failed += 1
        except Exception as e:
            print(f"✗ {test.__name__} failed: {e}")
            failed += 1
    
    print(f"\n{'='*40}")
    print(f"Results: {passed} passed, {failed} failed")
    print(f"{'='*40}")
    
    return failed == 0


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
