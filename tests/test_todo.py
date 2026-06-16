import pytest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


from todo import (
    add_task_to_later,
    add_task_to_maybe,
    add_task_to_now,
    add_task_to_soon,
    current_task,
    delete_task,
    flatten,
    list_tasks,
    load_tasks,
    write_tasks,
    )


@pytest.mark.parametrize("index, task_lists, deleted_task, result_task_lists", [
    (0, [['Eat', 'Sleep'], ['Clean', 'Exercise'], ['Write', 'Edit']], 'Eat', [['Sleep'], ['Clean', 'Exercise'], ['Write', 'Edit']]),
    (1, [['Eat', 'Sleep'], ['Clean', 'Exercise'], ['Write', 'Edit']], 'Sleep', [['Eat'], ['Clean', 'Exercise'], ['Write', 'Edit']]),
    (2, [['Eat', 'Sleep'], ['Clean', 'Exercise'], ['Write', 'Edit']], 'Clean', [['Eat', 'Sleep'], ['Exercise'], ['Write', 'Edit']]),
    (3, [['Eat', 'Sleep'], ['Clean', 'Exercise'], ['Write', 'Edit']], 'Exercise', [['Eat', 'Sleep'], ['Clean'], ['Write', 'Edit']]),
    (4, [['Eat', 'Sleep'], ['Clean', 'Exercise'], ['Write', 'Edit']], 'Write', [['Eat', 'Sleep'], ['Clean', 'Exercise'], ['Edit']]),
])
def test_delete_task(index, task_lists, deleted_task, result_task_lists):
    result = delete_task(index, task_lists)
    assert result == deleted_task
    assert task_lists == result_task_lists


@pytest.mark.parametrize("tasks, task_count, all_tasks, from_beginning, expected", [
    (['Eat', 'Sleep', 'Clean', 'Exercise'], 3, False, True, ['Eat', 'Sleep', 'Clean']),
    (['Eat', 'Sleep', 'Clean', 'Exercise'], 2, False, True, ['Eat', 'Sleep']),
    (['Eat', 'Sleep', 'Clean', 'Exercise'], 3, True, True, ['Eat', 'Sleep', 'Clean', 'Exercise']),
    (['Eat', 'Sleep', 'Clean', 'Exercise'], 3, False, False, ['Exercise', 'Clean', 'Sleep']),
    (['Eat', 'Sleep', 'Clean', 'Exercise'], 10, False, True, ['Eat', 'Sleep', 'Clean', 'Exercise']),
    (['Eat', 'Sleep', 'Clean', 'Exercise'], 10, False, False, ['Exercise', 'Clean', 'Sleep', 'Eat']),
])
def test_list_tasks(tasks, task_count, all_tasks, from_beginning, expected):
    result = list_tasks(tasks, task_count, all_tasks, from_beginning)
    assert result == expected


@pytest.mark.parametrize("list_of_lists, expected", [
    ([], []),
    ([[]], []),
    ([[1], [2], [3]], [1, 2, 3]),
    ([[1, 2], [], [3, 4]], [1, 2, 3, 4]),
    ([[1, 2, 3], [4, 5, 6]], [1, 2, 3, 4, 5, 6]),
    ([[1, [2, [3]]], [4, 5, 6]], [1, 2, 3, 4, 5, 6]),
    ([[['a']], ['b', ['c']]], ['a', 'b', 'c']),
    ([[True, False], [None]], [True, False, None]),
    ([[1, [2]], [[3, [4]]]], [1, 2, 3, 4]),
])
def test_flatten_nested_lists(list_of_lists, expected):
    assert flatten(list_of_lists) == expected


def test_add_task_to_now():
    task_lists = [['Eat', 'Sleep'], []]
    add_task_to_now('Clean', task_lists)
    assert task_lists == [['Clean', 'Eat', 'Sleep'], []]
    

def test_add_task_to_soon():
    task_lists = [['Eat', 'Sleep'], []]
    add_task_to_soon('Clean', task_lists)
    assert task_lists == [['Eat', 'Sleep', 'Clean'], []]


def test_add_task_to_later():
    task_lists = [['Eat', 'Sleep'], ['Clean']]
    add_task_to_later('Exercise', task_lists)
    assert task_lists == [['Eat', 'Sleep'], ['Exercise', 'Clean']]


def test_add_task_to_maybe():
    task_lists = [['Eat', 'Sleep'], ['Clean']]
    add_task_to_maybe('Exercise', task_lists)
    assert task_lists == [['Eat', 'Sleep'], ['Clean', 'Exercise']]


def test_current_task():
    tasks = ['Eat', 'Sleep']
    result = current_task(tasks)
    assert result == 'Eat'


def test_empty_task():
    tasks = []
    result = current_task(tasks)
    assert result == 'The task list is empty!'


def test_write_and_load_tasks(tmp_path):
    tasks = [['Eat', 'Sleep'], ['Clean', 'Exercise']]
    todo_file = tmp_path / "todo.yml"

    write_tasks(tasks, todo_file)
    loaded_tasks = load_tasks(todo_file)

    assert loaded_tasks == tasks