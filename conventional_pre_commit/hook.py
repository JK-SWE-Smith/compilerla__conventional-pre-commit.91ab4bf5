import argparse
import sys

from conventional_pre_commit import output
from conventional_pre_commit.format import ConventionalCommit

RESULT_SUCCESS = 0
RESULT_FAIL = 1


def main(argv=[]):
    """TODO: Implement this function"""
    parser = argparse.ArgumentParser(description='Validate conventional commit messages')
    parser.add_argument('message', nargs='?', help='The commit message to validate')
    parser.add_argument('-c', '--config', help='Path to configuration file')
    
    args = parser.parse_args(argv if argv else sys.argv[1:])
    
    commit_message = args.message
    
    if not commit_message:
        print("No commit message provided", file=sys.stderr)
        return RESULT_FAIL
    
    commit = ConventionalCommit(commit_message)
    
    if commit.is_valid():
        output.success(commit)
        return RESULT_SUCCESS
    else:
        output.failure(commit)
        return RESULT_FAIL


if __name__ == "__main__":
    raise SystemExit(main())
