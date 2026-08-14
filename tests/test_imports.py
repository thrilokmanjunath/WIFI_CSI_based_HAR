import sys
import os

# Add model to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../model')))

def test_imports():
    try:
        import dataset
        import train_lstm
        import data_calibration
        assert True
    except Exception as e:
        assert False, f"Import failed: {e}"

if __name__ == '__main__':
    test_imports()
    print("Tests passed.")
