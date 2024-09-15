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

    @classmethod
    def update(cls, model_instance):
        """Update a model instance in the CSV file based on its ID."""
        model_name = model_instance.__class__.__name__.lower()
        file_path = os.path.join(cls.data_folder, f'{model_name}.csv')

        if not os.path.exists(file_path):
            # File doesn't exist, cannot update
            return False  # Or raise an exception

        # Read all data
        with open(file_path, mode='r', newline='') as file:
            reader = csv.DictReader(file)
            rows = list(reader)
            fieldnames = reader.fieldnames

        # Check if 'id' field exists
        if 'id' not in fieldnames:
            raise KeyError("Post not found")

        # Update the row with matching ID
        id_str = str(model_instance.id)
        updated = False
        for row in rows:
            if row['id'] == id_str:
                # Update row with model_instance data
                for key in fieldnames:
                    if key in model_instance.__dict__:
                        row[key] = str(model_instance.__dict__[key])
                updated = True
                break

        if not updated:
            # No matching ID found
            raise KeyError("Post not found")

        # Write back all the rows
        with open(file_path, mode='w', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)

        return True

    @classmethod
    def delete_by_id(cls, model_class, id: str):
        """Delete a model instance from the CSV file by ID."""
        model_name = model_class.__name__.lower()
        file_path = os.path.join(cls.data_folder, f'{model_name}.csv')

        if not os.path.exists(file_path):
            # File doesn't exist, cannot delete
            return False  # Or raise an exception

        # Read all data
        with open(file_path, mode='r', newline='') as file:
            reader = csv.DictReader(file)
            rows = list(reader)
            fieldnames = reader.fieldnames

        # Check if 'id' field exists
        if 'id' not in fieldnames:
            raise ValueError("ID field 'id' not found in CSV file.")

        # Filter out the row with the given ID
        new_rows = [row for row in rows if row['id'] != str(id)]

        # Check if any row was deleted
        if len(new_rows) == len(rows):
            # No matching ID found
            return False  # Or raise an exception

        # Write back the remaining rows
        with open(file_path, mode='w', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(new_rows)

        return True
