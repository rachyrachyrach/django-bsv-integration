#!/usr/bin/env python3
"""
Test script to verify package installation and basic functionality
"""
import os
import sys
import django
from django.conf import settings
from django.test.utils import get_runner

# Configure Django settings for testing
if not settings.configured:
    settings.configure(
        DEBUG=True,
        DATABASES={
            'default': {
                'ENGINE': 'django.db.backends.sqlite3',
                'NAME': ':memory:',
            }
        },
        INSTALLED_APPS=[
            'django.contrib.admin',
            'django.contrib.auth',
            'django.contrib.contenttypes',
            'django.contrib.sessions',
            'bsv_integration',
        ],
        SECRET_KEY='test-key-for-package-testing',
        USE_TZ=True,
    )

django.setup()

def test_package_import():
    """Test that package imports correctly"""
    try:
        from bsv_integration import models, utils, admin
        from bsv_integration.models import BSVWallet, BSVTransaction
        from bsv_integration.utils import generate_wallet_keys, validate_bsv_address
        print("✓ Package imports successfully")
        return True
    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False

def test_model_creation():
    """Test that models can be created"""
    try:
        from bsv_integration.models import BSVWallet, BSVTransaction
        
        # Test that model classes can be instantiated (without saving)
        wallet_fields = {
            'name': "Test Wallet",
            'address': "1BvBMSEYstWetqTFn5Au4m4GFg7xJaNVN2",
            'public_key': "test_public_key",
            'private_key': "test_private_key",
            'network': "testnet"
        }
        
        # This tests the model class definition without database operations
        wallet_instance = BSVWallet(**wallet_fields)
        
        transaction_fields = {
            'txid': "test_txid_12345",
            'amount': 0.001,
            'recipient_address': "1BvBMSEYstWetqTFn5Au4m4GFg7xJaNVN2",
            'transaction_type': 'transfer'
        }
        
        transaction_instance = BSVTransaction(**transaction_fields)
        
        print("✓ Model creation works")
        return True
    except Exception as e:
        print(f"✗ Model creation error: {e}")
        return False

def test_utility_functions():
    """Test utility functions"""
    try:
        from bsv_integration.utils import validate_bsv_address, satoshis_to_bsv, bsv_to_satoshis
        
        # Test address validation
        valid_address = "1BvBMSEYstWetqTFn5Au4m4GFg7xJaNVN2"
        invalid_address = "invalid_address"
        
        assert validate_bsv_address(valid_address) == True
        assert validate_bsv_address(invalid_address) == False
        
        # Test conversion functions
        assert satoshis_to_bsv(100000000) == 1.0
        assert bsv_to_satoshis(1.0) == 100000000
        
        print("✓ Utility functions work correctly")
        return True
    except Exception as e:
        print(f"✗ Utility function error: {e}")
        return False

def main():
    """Run all tests"""
    print("Testing django-bsv-integration package...")
    print("-" * 40)
    
    tests = [
        test_package_import,
        test_model_creation,
        test_utility_functions,
    ]
    
    passed = 0
    for test in tests:
        if test():
            passed += 1
    
    print("-" * 40)
    print(f"Tests passed: {passed}/{len(tests)}")
    
    if passed == len(tests):
        print("🎉 All tests passed! Package is working correctly.")
        return 0
    else:
        print("❌ Some tests failed. Check the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
