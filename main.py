from os import path, getcwd
import sys
import json
import os
from typing import Dict, List, Tuple
from dotenv import load_dotenv, set_key
from classwork_organiser import ClassworkOrganiser


def _env_path() -> str:
    return path.join(path.dirname(path.abspath(__file__)), ".env")


def _load_env() -> None:
    load_dotenv(_env_path(), override=True)


def load_allowed_semesters() -> List[str]:
    """
    Load the list of allowed semester names from .env.

    Returns:
        List[str]: A list of allowed semester names.
    """
    _load_env()
    raw = os.getenv("ALLOWED_SEMESTERS", '["Autumn", "Spring", "Annual"]')
    return json.loads(raw)


def save_semester_to_env(semester_name: str) -> None:
    """
    Add a new semester name to the ALLOWED_SEMESTERS key in .env.

    Args:
        semester_name (str): The new semester name to add.
    """
    semesters = load_allowed_semesters()
    if semester_name not in semesters:
        semesters.append(semester_name)
        set_key(_env_path(), "ALLOWED_SEMESTERS", json.dumps(semesters))
        print(f"Added '{semester_name}' to allowed semesters in .env.")


def load_activity_weeks(is_annual: bool = False) -> Dict[str, Dict[str, int]]:
    """
    Load activity week ranges from .env.

    Args:
        is_annual (bool): Whether to load annual semester ranges (default: False for regular semester).

    Returns:
        Dict[str, Dict[str, int]]: Dictionary mapping activity names to their start/end weeks.
    """
    _load_env()
    if is_annual:
        key = "ACTIVITY_WEEKS_ANNUAL"
        default = '{"Lectures": {"start": 1, "end": 26}, "Labs": {"start": 2, "end": 25}, "Lecture Classwork": {"start": 1, "end": 26}}'
    else:
        key = "ACTIVITY_WEEKS_REGULAR"
        default = '{"Lectures": {"start": 1, "end": 12}, "Labs": {"start": 1, "end": 12}, "Lecture Classwork": {"start": 1, "end": 12}}'
    return json.loads(os.getenv(key, default))


def get_academic_year() -> str:
    """
    Prompt the user to input the academic year.

    This function continuously prompts the user until a valid academic year
    (a numeric value) is provided. It raises a `ValueError`
    if the input isn't a valid number and asks the user to re-enter the value.

    Returns:
        str: The academic year as a string. The return value is guaranteed

    Raises:
        ValueError: If the user enters a non-numeric value for the academic year.

    Example:
        >>> get_academic_year()
        Enter the academic year (e.g., 1, 2, 3): 2
        '2'
    """
    while True:
        try:
            input_year = input("Enter the academic year (e.g., 1, 2, 3): ").strip()
            if not input_year.isdigit():
                raise ValueError("Academic year must be a valid number.")
            return input_year
        except ValueError as error:
            print(error)


def determine_base_directory(course_title: str) -> str:
    """
    Determine the base directory for classwork by searching for an existing course directory.

    Walks up the directory tree from the script's location looking for a directory whose
    name matches course_title (case-insensitive). Falls back to creating a new directory
    under the current working directory if no match is found.

    Args:
        course_title (str):
        The name of the course (e.g., "Bachelor of Computer Science" or "Masters of Data Science").

    Returns:
        str:
            The absolute path to the base directory where classwork files will be organised.

    Example:
        >>> determine_base_directory("Masters of Data Science")
        Found existing course directory: /mnt/Data/University/USQ/Masters of Data Science
        '/mnt/Data/University/USQ/Masters of Data Science'
    """
    script_dir = path.dirname(path.abspath(__file__))
    current = script_dir

    while True:
        if path.basename(current).lower() == course_title.lower():
            print(f"Found existing course directory: {current}")
            return current
        parent = path.dirname(current)
        if parent == current:  # reached filesystem root without a match
            break
        current = parent

    base_directory = path.join(getcwd(), course_title)
    print(f"Course directory not found. Using: {base_directory}")
    return base_directory


def get_semester_subjects() -> Dict[str, List[Tuple[str, str]]]:
    """
    Prompt the user to input semester terms and their respective subjects.

    This function allows the user to input information about subjects for each semester, including the semester
    name and the corresponding subject codes and names. The user can enter multiple subjects per semester, and
    can specify multiple semesters. Input terminates when the user types 'done'. The function ensures that at least
    one subject is entered for each semester and raises errors for invalid inputs.

    Returns:
        Dict[str, List[Tuple[str, str]]]: A dictionary where the keys are semester names (e.g., 'Trimester 1')
                                           and the values are lists of tuples. Each tuple contains a subject code and subject name.

    Raises:
        ValueError: If the semester name is invalid or if no subjects are entered for a semester.

    Example:
        >>> get_semester_subjects()
        Enter the semester name (e.g., Trimester 1, or 'done' to finish): Trimester 1
        Enter the subject code (or 'done' to finish this semester): CSC5020
        Enter the subject name for CSC5020: Foundations of Programming
        Enter the subject code (or 'done' to finish this semester): done
        {'Trimester 1': [('CSC5020', 'Foundations of Programming')]}
    """
    semester_subjects: Dict[str, List[Tuple[str, str]]] = {}
    allowed_semesters = load_allowed_semesters()

    while True:
        try:
            print(f"Allowed semesters: {', '.join(allowed_semesters)}")
            semester = input("Enter the semester name (or 'done' to finish): ").strip().title()

            if semester.lower() == "done":
                break

            if not semester:
                raise ValueError("Semester name cannot be empty.")

            if semester not in allowed_semesters:
                add_new = input(f"'{semester}' is not in the allowed list. Add it? (y/n): ").strip().lower()
                if add_new == 'y':
                    save_semester_to_env(semester)
                    allowed_semesters = load_allowed_semesters()
                else:
                    print("Semester not added. Please use an existing semester name.")
                    continue

            subjects = []
            while True:
                subject_code = input("Enter the subject code (or 'done' to finish this semester): ").strip()

                if subject_code.lower() == "done":
                    break

                subject_name = input(f"Enter the subject name for {subject_code}: ").strip()
                if not subject_name:
                    raise ValueError("Subject name cannot be empty.")

                subjects.append((subject_code, subject_name))

            if not subjects:
                raise ValueError("At least one subject must be entered for the semester.")
            semester_subjects[semester] = subjects
        except ValueError as error:
            print(error)
    return semester_subjects


def main(course_title: str) -> None:
    """
    Main function to initiate the classwork directory creation process.

    Args:
        course_title (str):
            The name of the course (e.g., "Masters of Data Science").

    Raises:
        KeyboardInterrupt: If the user interrupts the program (e.g., via Ctrl+C).
        Exception: If any unexpected errors occur during execution.
    """
    try:
        base_directory = determine_base_directory(course_title)
        academic_year = get_academic_year()
        semester_subjects = get_semester_subjects()

        activity_weeks_regular = load_activity_weeks(is_annual=False)
        activity_weeks_annual = load_activity_weeks(is_annual=True)

        organiser = ClassworkOrganiser(base_directory, academic_year, semester_subjects,
                                       activity_weeks_regular, activity_weeks_annual)
        organiser.create_year_and_subject_dirs()
    except KeyboardInterrupt:
        print("\nProgram interrupted by the user. Exiting...")
        sys.exit(0)
    except (FileNotFoundError, OSError, ValueError) as error:
        print(f"An error occurred: {error}")


if __name__ == "__main__":
    _load_env()
    COURSE_NAME = os.getenv("COURSE_NAME", "Bachelor of Computer Science")
    main(COURSE_NAME)
