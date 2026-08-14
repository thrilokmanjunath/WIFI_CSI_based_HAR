import os
import numpy as np
import pandas as pd

def create_mock_dataset(base_path):
    rooms = ["bedroom_lviv", "parents_home", "vitalnia_lviv"]
    subrooms = [["1", "2", "3", "4"], ["1"], ["1", "2", "3", "4", "5"]]
    
    os.makedirs(base_path, exist_ok=True)
    
    for i, room in enumerate(rooms):
        for subroom in subrooms[i]:
            dir_path = os.path.join(base_path, room, subroom)
            os.makedirs(dir_path, exist_ok=True)
            
            # Create a small fake data.csv
            # According to dataset.py, it reads amplitudes and phases.
            # Assuming 5GHz, subcarriers = 114, antenna pairs = 4.
            # Thus, columns: [something] + 114*4 amps + 114*4 phases = 1 + 456 + 456 = 913 columns
            data = np.random.rand(10, 913)
            pd.DataFrame(data).to_csv(os.path.join(dir_path, "data.csv"), header=False, index=False)
            
            # Create fake label.csv
            # label.csv has label string in 2nd column
            labels = ["walking", "sitting", "standing", "lying", "get_up", "get_down", "no_person"]
            label_data = pd.DataFrame({0: np.arange(10), 1: np.random.choice(labels, 10)})
            label_data.to_csv(os.path.join(dir_path, "label.csv"), header=False, index=False)

if __name__ == "__main__":
    create_mock_dataset("dataset")
    print("Mock dataset created successfully.")
