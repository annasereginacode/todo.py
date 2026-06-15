import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from todo import add_task_to_now

def test_add_task_to_now():
    task_lists = [['Eat', 'Sleep'], []]
    add_task_to_now('Clean', task_lists)
    assert task_lists == [['Clean', 'Eat', 'Sleep'], []]
    

