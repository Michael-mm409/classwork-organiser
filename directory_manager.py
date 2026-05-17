from os import makedirs, path
from typing import List


class DirectoryManager:
    """
    A class to manage the creation of directories.
    
    This class provides methods to create directories and subdirectories,
    ensuring that the specified paths exist. It can create a base directory
    and any necessary internediate directories.
    
    Attributes:
        base_directory (str): The base directory to be managed.
        
    Methods:
        create_directory(directory_path: str) -> None:
            Create a directory and all intermediate-level directories if they do not already exist.
        create_subdirectories(base_directory: str, subdirectories: List[str]) -> List[str]:
            Create specified subdirectories if they do not already exist under a base directory.
    Raises:
        OSError: If the base directory cannot be created due to a file system error.
    """
    def __init__(self, base_directory: str) -> None:
        self.base_directory = base_directory
        self.create_directory(self.base_directory)

    @staticmethod
    def create_directory(directory_path: str) -> None:
        """
        Create a directory and all intermediate-level directories if they do not already exist.

        This static method ensures that the specified directory path exists. 
        If it does not exist, it will create the directory and any necessary intermediate directories.

        Args:
            directory_path (str): 
                The path of the directory to be created, which may include intermediate subdirectories.

        Raises:
            OSError: 
                If the directory cannot be created due to a file system error, 
                such as lack of permissions or an invalid path.

        Example:
            >>> create_directory("/home/user/Documents/project")
            Directory path '/home/user/Documents/project' created.
        """
        try:
            if not path.exists(directory_path):
                makedirs(directory_path)
                print(f"Directory path '{directory_path}' created.")
        except OSError as error:
            print(f"Failed to create directory: '{directory_path}: {error}'")

    def create_subdirectories(self, base_directory: str, subdirectories: List[str]) -> List[str]:
        """
        Create specified subdirectories if they do not already exist under a base directory.

        This method takes a list of subdirectory names and creates them under the provided base directory. 
        If a subdirectory already exists, it is skipped.

        Args:
            base_directory (str):
                The base directory where subdirectories will be created.
                This directory must already exist.
            subdirectories (List[str]): 
                A list of subdirectory names (strings) to be created under the base directory.

        Returns:
            List[str]: A list of paths to the subdirectories that were successfully created.

        Raises:
            OSError: If any of the subdirectories cannot be created due to file system issues.

        Example:
            >>> create_subdirectories("/home/user/Documents", ["project1", "project2"])
            ['/home/user/Documents/project1', '/home/user/Documents/project2']
        """
        created_dirs = []

        # Iterate over each subdirectory name
        for subdir in subdirectories:
            # Construct the full path for the subdirectory
            subdir_path = path.join(base_directory, subdir)
            # Create the subdirectory
            self.create_directory(subdir_path)
            # Add the created subdirectory path to the list
            created_dirs.append(subdir_path)
        return created_dirs


class WeekDirectoryManager:
    """
    A class to manage the creation of weekly directories.
    
    This class is responsible for managing the creation of directories for weekly assignments or materials under
    a given base directory. It is particularly useful for creating directories for multiple weeks of a course.
    
    Args:
        base_directory (str):
            The base directory where weekly directories will be created.
        weeks (int):
            The number of weeks for which directories will be created (default is 13 weeks).
    
    Methods:
        create_weekly_directories(m_subj_dir: str, classwork_dir: str, start_week: int = 1, weeks: int = None) -> None:
            Create weekly directories under a specific classwork directory.
        __create_week_directory(classwork_dir: str, week: int) -> str:
            Create a directory for a specific week under the classwork directory
    Raises:
        OSError: If the base directory cannot be created or accessed during initialization."""
    
    def __init__(self, base_directory: str, weeks: int = 13) -> None:
        self.base_directory = base_directory
        self.weeks = weeks
        self.directory_manager = DirectoryManager(self.base_directory)

    def create_weekly_directories(self, m_subj_dir: str, classwork_dir: str, start_week: int = 1, weeks: int = None) -> None:
        """
        Create weekly directories under a specific classwork directory.

        This method creates directories for each week (from the start week up to the specified number of weeks) 
        within a given classwork directory. Each directory is named according to the week number (e.g., 'Week 1', 'Week 2').

        Args:
            m_subj_dir (str):
                The base directory for the subject to be used as the parent directory for classwork.
            classwork_dir (str):
                The name of the classwork directory under which weekly directories will be created.
            start_week (int):
                The starting week for directory creation. Defaults to 1.
            weeks (int): 
                The total number of weeks for which directories will be created. 
                If None, the default number of weeks from the class initialization will be used.

        Raises:
            OSError: If a directory cannot be created due to file system errors, 
            such as insufficient permissions.

        Example:
            >>> create_weekly_directories("/home/user/CS101", "assignments", start_week=1, weeks=12)
            Creates directories for Week 1, Week 2, ..., 
            Week 12 under "/home/user/CS101/assignments"
        """
        if weeks is None:
            weeks = self.weeks

        # Construct the full path for the classwork directory
        classwork_path = path.join(m_subj_dir, classwork_dir)

        try:
            # Iterate over the range of weeks
            for week in range(start_week, weeks + 1):
                # Create a directory for each week
                self.__create_week_directory(classwork_path, week)
        except OSError as error:
            print(f"File system error creating weekly directories: {type(error)}, {error}")
        except ValueError as error:
            print(f"Value error creating weekly directories: {type(error)}, {error}")

    def __create_week_directory(self, classwork_dir: str, week: int) -> str:
        """
        Create a directory for a specific week under the classwork directory.

        This helper method is called by `create_weekly_directories`
        to create a directory for an individual week. It names the directory as 'Week {week_number}' (e.g., 'Week 1', 'Week 2').

        Args:
            classwork_dir (str): The base directory for classwork.
            week (int): The week number for which the directory will be created.

        Returns:
            str: The path to the created week directory.

        Raises:
            OSError: If the directory cannot be created due to file system errors.

        Example:
            >>> __create_week_directory("/home/user/CS101/assignments", 1)
            '/home/user/CS101/assignments/Week 1'
        """
        # Construct the path for the week directory
        week_dir = path.join(classwork_dir, f"Week {week}")

        # Create the week directory
        self.directory_manager.create_directory(week_dir)
        return week_dir
