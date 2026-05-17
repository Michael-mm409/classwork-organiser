from typing import List, Tuple
from os import path

from directory_manager import DirectoryManager, WeekDirectoryManager


class SubjectManager(object):
    def __init__(self, directory_manager: DirectoryManager, week_directory_manager: WeekDirectoryManager):
        """
        Initialize SubjectManager with the given directory and week directory managers.

        Args:
            directory_manager (DirectoryManager): The DirectoryManager instance used to manage directory creation.
            week_directory_manager (WeekDirectoryManager): The WeekDirectoryManager instance used for creating weekly directories.
        
        Example:
            subject_manager = SubjectManager(directory_manager, week_directory_manager)
        """
        self.directory_manager = directory_manager
        self.week_directory_manager = week_directory_manager

    def create_subject_directories(self, semester_dir: str, subjects: List[Tuple[str, str]], 
                                   activity_weeks: dict = None):
        """
        Create directories for each subject under the given semester directory. This includes creating
        a main directory for each subject and subdirectories for assessments, lectures, labs, and classwork.

        Args:
            semester_dir (str): The directory path for the semester, typically a subdirectory of the year directory.
            subjects (List[Tuple[str, str]]): A list of tuples, each containing a subject code (str) and subject name (str).
            activity_weeks (dict): Optional dictionary mapping activity names to their start/end week ranges.
        
        Raises:
            ValueError: If any subject tuple does not contain exactly two elements (subject code and name).
            OSError: If the directory cannot be created due to file system issues.
        
        Example:
            subjects = [("CS101", "Computer Science Basics"), ("MATH101", "Calculus I")]
            subject_manager.create_subject_directories("/path/to/Autumn", subjects)
        """
        # Determine if the semester is "Annual" to set the appropriate end week
        semester_name = path.basename(semester_dir)
        end_week = 26 if semester_name.lower() == "annual" else 13

        if not all(isinstance(subject, tuple) and len(subject) == 2 for subject in subjects):
            raise ValueError("Each subject must be a tuple containing a code and a name.")

        for subject_code, subject_name in subjects:
            # Construct the subject directory path
            subject_dir = path.join(semester_dir, f"{subject_code} - {subject_name}")
            try:
                self.directory_manager.create_directory(subject_dir)
            except OSError as error:
                print(f"Failed to create directory {subject_dir}: {error}")
                continue  # Skip to next subject

            # Pass the correct end_week and activity_weeks to create subject subdirectories
            self.create_subject_subdirectories(subject_dir, end_week, activity_weeks)

    def create_subject_subdirectories(self, subject_dir: str, end_week: int=13, activity_weeks: dict = None):
        """
        Create subject-specific subdirectories and weekly subdirectories for lectures, labs, and classwork.

        This method creates the following subdirectories under each subject directory:
        - Assessments
        - Lectures
        - Labs
        - Lecture Classwork

        It then creates weekly subdirectories under "Labs" and "Lecture Classwork" based on the specified end week
        or the configured activity_weeks.

        Args:
            subject_dir (str): The base directory for the subject.
            end_week (int): The number of weeks for which to create subdirectories (default is 13).
            activity_weeks (dict): Optional dictionary mapping activity names to their start/end week ranges.
        
        Raises:
            OSError: If the subdirectories cannot be created.
            KeyError: If an expected subdirectory name is not found in the list of created subdirectories.
        
        Example:
            subject_dir = "/path/to/subject"
            subject_manager.create_subject_subdirectories(subject_dir, end_week=13)
        """
        # Define subdirectories for the subject
        subdirectories: List[str] = ["Assessments", "Lectures", "Labs", "Lecture Classwork"]
        try:
            # Create the subdirectories (Assessments, Lectures, Labs, Lecture Classwork)
            created_subdirectories: List[str] = self.directory_manager.create_subdirectories(subject_dir, subdirectories)
        except OSError as error:
            print(f"Failed to create subdirectories under {subject_dir}: {error}")
            return  # Skip further processing if subdirectories could not be created
        
        # Use configured activity_weeks if provided, otherwise use defaults
        if activity_weeks:
            week_info = {}
            for activity_name, week_range in activity_weeks.items():
                week_info[activity_name] = {
                    "start_week": week_range.get("start", 1),
                    "end_week": week_range.get("end", end_week)
                }
        else:
            # Default week ranges
            week_info = {
                "Labs": {"start_week": 2, "end_week": end_week - 1},
                "Lecture Classwork": {"start_week": 1, "end_week": end_week}
            }

        for subdir, info in week_info.items():
            try:
                # Find the path for the subdirectory and create weekly directories
                subdir_path = created_subdirectories[subdirectories.index(subdir)]
                self.week_directory_manager.create_weekly_directories(
                    subject_dir,
                    subdir_path,
                    start_week=info["start_week"],
                    weeks=info["end_week"]
                )
            except KeyError as error:
                print(f"Error creating weekly directories for {subdir}: {error}")