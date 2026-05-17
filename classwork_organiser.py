"""
Module for organising classwork directories by year, semester, and subject.

This module provides the ClassworkOrganiser class, which helps in creating
a structured directory layout for academic years, semesters, and subjects.
"""
from typing import List, Tuple, Dict
from os import path

from subject_manager import SubjectManager
from directory_manager import DirectoryManager, WeekDirectoryManager

class ClassworkOrganiser:
    """
    Class to organise classwork directories by year, semester, and subject.
    
    Args:
        base_directory (str): The base directory where year and subject folders will be created.
        year (str): The academic year for which directories are to be created.
        semester_subjects (Dict[str, List[Tuple[str, str]]]): A dictionary where:
            - Keys are semester names (e.g., "Autumn", "Spring").
            - Values are lists of subject tuples (code, name) for each semester.
        activity_weeks_regular (Dict[str, Dict[str, int]]): Week ranges for regular semester activities.
        activity_weeks_annual (Dict[str, Dict[str, int]]): Week ranges for annual semester activities.
        
        Raises:
            ValueError: If `semester_subjects` is not properly structured,
            such as when it is not a dictionary or contains invalid subject tuples.
    """
    def __init__(self, base_directory: str, year: str,
                 semester_subjects: Dict[str, List[Tuple[str, str]]],
                 activity_weeks_regular: Dict[str, Dict[str, int]] = None,
                 activity_weeks_annual: Dict[str, Dict[str, int]] = None) -> None:
        if not isinstance(semester_subjects, dict):
            raise ValueError("semester_subjects must be a dictionary " +
                             "with semesters as keys and lists of (code, name) tuples as values.")

        self.base_directory = base_directory
        self.year = year
        self.semester_subjects = semester_subjects
        self.activity_weeks_regular = activity_weeks_regular or {}
        self.activity_weeks_annual = activity_weeks_annual or {}

        self.directory_manager = DirectoryManager(self.base_directory)
        self.week_directory_manager = WeekDirectoryManager(self.base_directory)
        self.subject_manager = SubjectManager(self.directory_manager, self.week_directory_manager)

    def create_year_and_subject_dirs(self) -> None:
        """
        Create the year directory and corresponding subject directories for all semesters.
        
        The method constructs the directory structure under the base directory:
            - A main directory for the academic year (e.g., "Year2024").
            - Subdirectories for each semester (e.g., "Autumn", "Spring").
            - Subject directories within each semester directory based on the provided
            `semester_subjects`.

        Raises:
            OSError: If a directory cannot be created due to file system errors,
            such as permission issues or invalid paths.
            RuntimeError: If there is any failure during the creation of directories.
        
        Example:
            Calling `create_year_and_subject_dirs()` will result in a structure like:
            /path/to/base/Year2024/Autumn/CS101
            /path/to/base/Year2024/Spring/CS102

        This method also interacts with the `SubjectManager` and `DirectoryManager` 
        classes to ensure subject directories are created correctly under each semester.
        """
        try:
            # Construct and create the year directory
            year_dir = path.join(self.base_directory, f"Year {self.year}")
            if not path.exists(year_dir):
                self.directory_manager.create_directory(year_dir)

            # Create semester and subject directories
            for semester, subjects in self.semester_subjects.items():
                semester_dir = path.join(year_dir, semester)
                self.directory_manager.create_directory(semester_dir)
                
                # Determine which activity weeks to use based on semester
                is_annual = semester.lower() == "annual"
                activity_weeks = self.activity_weeks_annual if is_annual else self.activity_weeks_regular
                
                self.subject_manager.create_subject_directories(semester_dir, subjects, activity_weeks)
        except Exception as error:
                raise RuntimeError(f"Failed to create year and subject directories: {error}") from error
