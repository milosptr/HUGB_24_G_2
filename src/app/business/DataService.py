import csv
import os


class DataService:
    """
    Service class for saving and loading model instances to and from CSV files
    """
    data_folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../data')
    data_folder = os.path.abspath(data_folder)  # Make it an absolute path

    @classmethod
    def save(cls, model_instance):
        """Save a model instance to a CSV file based on the model's class name."""
        model_name = model_instance.__class__.__name__.lower()
        file_path = os.path.join(cls.data_folder, f'{model_name}.csv')

        # Ensure data folder exists
        if not os.path.exists(cls.data_folder):
            os.makedirs(cls.data_folder)

        # Get model attributes as dictionary
        model_data = model_instance.__dict__

        # Save data to CSV
        with open(file_path, mode='a', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=model_data.keys())

            # Write header only once (when the file is empty)
            if file.tell() == 0:
                writer.writeheader()

            writer.writerow(model_data)

    @classmethod
    def load(cls, model_class):
        """Load all instances of a model from a CSV file."""
        model_name = model_class.__name__.lower()
        file_path = os.path.join(cls.data_folder, f'{model_name}.csv')
        instances = []

        if not os.path.exists(file_path):
            return instances  # Return an empty list if no file exists

        with open(file_path, mode='r', newline='') as file:
            reader = csv.DictReader(file)
            for row in reader:
                # Create an instance of the model class dynamically with the row data
                instance = model_class.init_from_data(row)
                instances.append(instance)

        return instances
