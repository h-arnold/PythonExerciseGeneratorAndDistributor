"""Structural contract for the ex001 procedures-and-functions refactor.

The refactor is graded twice: by the pytest suite and by the student self-check
table. Both load this module, so the structure the task prescribes and the
structure the checks enforce cannot drift apart.

Every check returns a list of student-facing problem messages; an empty list
means the part satisfies its prescribed structural end state. Each task in the
notebook states the names, parameter lists, call sites and required absences
that appear here.
"""

from __future__ import annotations

import ast
from collections.abc import Sequence

from exercise_runtime_support.exercise_framework import (
    extract_tagged_code,
    resolve_exercise_notebook_path,
)

_EXERCISE_KEY = "ex001_subroutines_refactor_procedures_and_functions"
_GREETING_LINE_COUNT = 2
_CHILD_TICKET_PRICE = 5
_ADULT_TICKET_PRICE = 9
_TICKET_FUNCTION_COUNT = 2


def issues_for(exercise_no: int) -> list[str]:
    """Return the structural problems in exercise part *exercise_no*.

    Every part is also held to the one-thing-per-line (§3.9) rule, so the
    pytest structure tests and both student-checker rows inherit the style
    check without a separate mirror.
    """
    try:
        tree = _tree(exercise_no)
    except SyntaxError as exc:
        return [f"The cell does not parse: {exc.msg} (line {exc.lineno})."]
    issues = _CHECKS[exercise_no](tree)
    issues.extend(_one_thing_per_line_errors(tree))
    return issues


def _tree(exercise_no: int) -> ast.Module:
    notebook_path = resolve_exercise_notebook_path(_EXERCISE_KEY)
    code = extract_tagged_code(notebook_path, tag=f"exercise{exercise_no}")
    return ast.parse(code)


# ── AST helpers ──────────────────────────────────────────────────────────────


def _calls(node: ast.AST, name: str) -> list[ast.Call]:
    """Return every call to *name* anywhere in *node*."""
    return [
        child
        for child in ast.walk(node)
        if isinstance(child, ast.Call)
        and isinstance(child.func, ast.Name)
        and child.func.id == name
    ]


def _nodes_outside_functions(tree: ast.Module) -> list[ast.AST]:
    """Return the nodes that belong to the main code, not to any subroutine."""
    nodes: list[ast.AST] = []

    def visit(children: Sequence[ast.AST]) -> None:
        for child in children:
            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            nodes.append(child)
            visit(list(ast.iter_child_nodes(child)))

    visit(tree.body)
    return nodes


def _main_calls(tree: ast.Module, name: str) -> list[ast.Call]:
    """Return calls to *name* made by the main code."""
    return [
        node
        for node in _nodes_outside_functions(tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == name
    ]


def _prints(node: ast.AST) -> list[ast.Call]:
    """Return the print calls inside *node*."""
    return _calls(node, "print")


def _main_prints(tree: ast.Module) -> list[ast.Call]:
    """Return the print calls made by the main code."""
    return [node for node in _main_calls(tree, "print")]


def _mentions(print_call: ast.Call, fragment: str) -> bool:
    """Return True when *print_call* prints a string containing *fragment*."""
    return any(fragment in text for text in _string_constants(print_call))


def _string_constants(node: ast.AST) -> list[str]:
    """Return every string literal inside *node*, f-string parts included."""
    return [
        child.value
        for child in ast.walk(node)
        if isinstance(child, ast.Constant) and isinstance(child.value, str)
    ]


def _binops(
    node: ast.AST,
    op_type: type[ast.operator],
    *,
    constant: object | None = None,
) -> list[ast.BinOp]:
    """Return binary operations of *op_type*, optionally using *constant*."""
    return [
        child
        for child in ast.walk(node)
        if isinstance(child, ast.BinOp)
        and isinstance(child.op, op_type)
        and (
            constant is None
            or any(
                isinstance(side, ast.Constant) and side.value == constant
                for side in (child.left, child.right)
            )
        )
    ]


def _within(node: ast.AST, target: ast.AST) -> bool:
    """Return True when *target* is part of *node*."""
    return any(child is target for child in ast.walk(node))


def _calls_in(statements: Sequence[ast.stmt], name: str) -> list[ast.Call]:
    """Return calls to *name* inside the given statement block."""
    calls: list[ast.Call] = []
    for statement in statements:
        calls.extend(_calls(statement, name))
    return calls


def _main_loops(tree: ast.Module) -> list[ast.For]:
    """Return the module-level ``for`` loops."""
    return [node for node in tree.body if isinstance(node, ast.For)]


def _main_ifs(tree: ast.Module) -> list[ast.If]:
    """Return the module-level ``if`` statements."""
    return [node for node in tree.body if isinstance(node, ast.If)]


def _assigned_constant(node: ast.AST, name: str) -> object | None:
    """Return the constant assigned to *name* inside *node*, if any."""
    for child in ast.walk(node):
        if (
            isinstance(child, ast.Assign)
            and isinstance(child.value, ast.Constant)
            and any(
                isinstance(target, ast.Name) and target.id == name
                for target in child.targets
            )
        ):
            return child.value.value
    return None


def _main_int_constants(tree: ast.Module) -> set[int]:
    """Return the integer literals appearing in the main code."""
    return {
        node.value
        for node in _nodes_outside_functions(tree)
        if isinstance(node, ast.Constant)
        and isinstance(node.value, int)
        and not isinstance(node.value, bool)
    }


# ── Shared requirement helpers ───────────────────────────────────────────────


def _require_subroutine(
    tree: ast.Module,
    name: str,
    parameters: Sequence[str],
    *,
    procedure: bool,
    issues: list[str],
) -> ast.FunctionDef | None:
    """Require *name* to be defined once with the prescribed signature."""
    kind = "procedure" if procedure else "function"
    definitions = [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.FunctionDef) and node.name == name
    ]
    signature = f"{name}({', '.join(parameters)})"
    if not definitions:
        issues.append(f"Define the {kind} {signature} before the main code.")
        return None
    if len(definitions) > 1:
        issues.append(f"Define {name} only once.")
    definition = definitions[0]
    actual = [argument.arg for argument in definition.args.args]
    if actual != list(parameters):
        issues.append(
            f"Give {name} the parameters ({', '.join(parameters)}) in that order "
            f"— found ({', '.join(actual) or 'none'})."
        )
    if definition.args.vararg or definition.args.kwarg:
        issues.append(f"{name} must take exactly these parameters.")
    returns_value = [
        node
        for node in ast.walk(definition)
        if isinstance(node, ast.Return) and node.value is not None
    ]
    if procedure and returns_value:
        issues.append(f"{name} is a procedure: it must not return a value.")
    if not procedure and not returns_value:
        issues.append(f"{name} is a function: it must return a value.")
    return definition


def _require_calls(
    tree: ast.Module,
    name: str,
    *,
    count: int,
    issues: list[str],
    arguments: Sequence[str] | None = None,
) -> list[ast.Call]:
    """Require *name* to be called *count* times from the main code."""
    main_calls = _main_calls(tree, name)
    total_calls = _calls(tree, name)
    if len(main_calls) != count:
        issues.append(
            f"Call {name} {count} time(s) from the main code — found {len(main_calls)}."
        )
    if len(total_calls) != count:
        issues.append(
            f"Call {name} exactly {count} time(s) in total — found {len(total_calls)}."
        )
    if arguments is not None and len(main_calls) == count:
        for call in main_calls:
            _require_arguments(call, name, arguments, issues)
    return main_calls


def _require_arguments(
    call: ast.Call,
    name: str,
    expected: Sequence[str],
    issues: list[str],
) -> None:
    """Require *call* to pass the named variables as its arguments."""
    actual = [
        argument.id if isinstance(argument, ast.Name) else "…"
        for argument in call.args
    ]
    if actual != list(expected):
        issues.append(
            f"Call {name} with the variables ({', '.join(expected)}) in that order "
            f"— found ({', '.join(actual) or 'none'})."
        )


def _require_only_within(
    operations: Sequence[ast.AST],
    definition: ast.FunctionDef | None,
    *,
    count: int,
    message: str,
    issues: list[str],
) -> None:
    """Require *count* matching operations, all inside *definition*."""
    if len(operations) != count:
        issues.append(message)
        return
    if definition is not None and not all(
        _within(definition, operation) for operation in operations
    ):
        issues.append(message)


def _require_print_message(
    definition: ast.FunctionDef | None,
    fragment: str,
    message: str,
    issues: list[str],
) -> None:
    """Require *definition* to print a message containing *fragment*."""
    if definition is not None and not any(
        _mentions(call, fragment) for call in _prints(definition)
    ):
        issues.append(message)


def _require_branch_call_counts(
    tree: ast.Module, names: Sequence[str], issues: list[str]
) -> None:
    """Require each named subroutine to be called exactly once in total."""
    for name in names:
        if len(_calls(tree, name)) != 1:
            issues.append(f"Call {name} exactly once, in its own branch.")


def _require_branch_arguments(
    calls: Sequence[tuple[ast.Call | None, str, list[str]]],
    issues: list[str],
) -> None:
    """Require each branch call to pass its named variable arguments."""
    for call, name, arguments in calls:
        if call is not None:
            _require_arguments(call, name, arguments, issues)


# ── §3.9 one-thing-per-line style ────────────────────────────────────────────

_OPERATIONS = (ast.BinOp, ast.Call, ast.UnaryOp)


def _one_thing_per_line_errors(tree: ast.Module) -> list[str]:
    """Return every one-thing-per-line (§3.9) violation in *tree*.

    Semantics follow the repository helper ``one_thing_per_line_errors`` in
    ``exercises/iteration/ex003_iteration_modify_while_loops/tests/construct_checks.py``
    (nested calls, operations inside ``print()``, f-string braces and mixed
    cast/calculate assignments), extended with the return rule this refactor
    prescribes: an extracted body calculates into a named variable before it
    returns that variable. Loop headers, condition tests, lone casts, lone
    calls, plain-name f-strings and self-referential accumulator updates are
    single steps and are not flagged.
    """
    errors: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.JoinedStr):
            errors.extend(_fstring_brace_errors(node))
        elif isinstance(node, ast.Call):
            errors.extend(_call_style_errors(node))
        elif isinstance(node, (ast.Assign, ast.AnnAssign)):
            errors.extend(_assignment_style_errors(node))
        elif isinstance(node, ast.AugAssign):
            errors.extend(_augassign_style_errors(node))
        elif isinstance(node, ast.Return):
            errors.extend(_return_style_errors(node))
    return list(dict.fromkeys(errors))


def _fstring_brace_errors(node: ast.JoinedStr) -> list[str]:
    """Require every f-string replacement field to be a plain variable name."""
    if any(
        isinstance(part, ast.FormattedValue) and not isinstance(part.value, ast.Name)
        for part in node.values
    ):
        return [
            "F-string braces must contain a plain variable name — "
            "calculate into a variable on its own line first."
        ]
    return []


def _call_style_errors(node: ast.Call) -> list[str]:
    """Require lone casts/calls and print() arguments that are single steps."""
    errors: list[str] = []
    if (
        isinstance(node.func, ast.Name)
        and node.func.id == "input"
        and (node.args or node.keywords)
    ):
        errors.append(
            "Print the prompt on its own line, then call input() with no argument."
        )
    if any(
        isinstance(child, ast.Call)
        for argument in node.args
        for child in ast.walk(argument)
    ):
        errors.append(
            "A call must not be nested inside another call — "
            "store the result in a variable on its own line."
        )
    if isinstance(node.func, ast.Name) and node.func.id == "print" and any(
        isinstance(child, _OPERATIONS)
        for argument in node.args
        for child in ast.walk(argument)
    ):
        errors.append(
            "Calculate into a variable before printing it — "
            "print() takes a variable or an f-string of plain names."
        )
    return errors


def _assignment_style_errors(node: ast.Assign | ast.AnnAssign) -> list[str]:
    """Reject an assignment that chains a cast or call into a calculation."""
    if (
        node.value is not None
        and isinstance(node.value, ast.BinOp)
        and any(isinstance(child, ast.Call) for child in ast.walk(node.value))
    ):
        return ["Cast or call on its own line, then calculate into a variable."]
    return []


def _augassign_style_errors(node: ast.AugAssign) -> list[str]:
    """Reject an augmented assignment that hides a cast or call."""
    if any(isinstance(child, ast.Call) for child in ast.walk(node.value)):
        return ["Cast or call on its own line, then update the variable."]
    return []


def _return_style_errors(node: ast.Return) -> list[str]:
    """Require a function to return a named variable, not a calculation."""
    if isinstance(node.value, (ast.BinOp, ast.Call)):
        return [
            "Return a named variable, not a calculation — "
            "work it out on its own line first."
        ]
    return []


# ── Exercise 1 — print_greeting ──────────────────────────────────────────────


def _check_ex1(tree: ast.Module) -> list[str]:
    issues: list[str] = []
    procedure = _require_subroutine(
        tree,
        "print_greeting",
        ["student_name", "classroom"],
        procedure=True,
        issues=issues,
    )
    _require_calls(
        tree,
        "print_greeting",
        count=1,
        issues=issues,
        arguments=["student_name", "classroom"],
    )
    if _main_prints(tree):
        issues.append(
            "The procedure does the printing — the main code must not call print()."
        )
    if procedure is not None:
        prints = _prints(procedure)
        if len(prints) != _GREETING_LINE_COUNT:
            issues.append("print_greeting must print the two greeting lines.")
        if not any(_mentions(call, "Hello, ") for call in prints):
            issues.append('print_greeting must print the "Hello, ...!" line.')
        if not any(_mentions(call, "Your classroom is ") for call in prints):
            issues.append('print_greeting must print the "Your classroom is ..." line.')
    return issues


# ── Exercise 2 — animal years ────────────────────────────────────────────────


def _check_ex2(tree: ast.Module) -> list[str]:
    issues: list[str] = []
    dog = _require_subroutine(
        tree, "print_dog_years", ["age"], procedure=True, issues=issues
    )
    tortoise = _require_subroutine(
        tree, "print_tortoise_years", ["age"], procedure=True, issues=issues
    )
    for name in ("print_dog_years", "print_tortoise_years"):
        _require_calls(
            tree, name, count=1, issues=issues, arguments=["age"]
        )
    _require_only_within(
        _binops(tree, ast.Mult, constant=7),
        dog,
        count=1,
        message="Work out the dog years (age * 7) exactly once, inside print_dog_years.",
        issues=issues,
    )
    _require_only_within(
        _binops(tree, ast.FloorDiv, constant=2),
        tortoise,
        count=1,
        message=(
            "Work out the tortoise years (age // 2) exactly once, "
            "inside print_tortoise_years."
        ),
        issues=issues,
    )
    main_prints = _main_prints(tree)
    if sum(1 for call in main_prints if _mentions(call, "human years")) != 1:
        issues.append("Keep the human years line in the main code.")
    if any(
        _mentions(call, "dog years") or _mentions(call, "tortoise years")
        for call in main_prints
    ):
        issues.append("The animal years lines must be printed inside their procedures.")
    return issues


# ── Exercise 3 — times table procedure in a loop ─────────────────────────────


def _check_ex3(tree: ast.Module) -> list[str]:
    issues: list[str] = []
    procedure = _require_subroutine(
        tree,
        "print_times_table_line",
        ["number"],
        procedure=True,
        issues=issues,
    )
    loops = _main_loops(tree)
    loop_calls = _calls_in(loops[0].body, "print_times_table_line") if loops else []
    if len(loops) != 1:
        issues.append("Keep one for loop in the main code.")
    if len(_calls(tree, "print_times_table_line")) != 1 or len(loop_calls) != 1:
        issues.append("Call print_times_table_line once inside the for loop.")
    elif loop_calls:
        _require_arguments(loop_calls[0], "print_times_table_line", ["number"], issues)
    if _main_prints(tree):
        issues.append(
            "Move the print into print_times_table_line — "
            "the main code must not call print()."
        )
    _require_only_within(
        _binops(tree, ast.Mult, constant=7),
        procedure,
        count=1,
        message="Work out 7 * number exactly once, inside print_times_table_line.",
        issues=issues,
    )
    return issues


# ── Exercise 4 — hot / cold procedures from one selection ────────────────────


def _check_ex4(tree: ast.Module) -> list[str]:
    issues: list[str] = []
    hot = _require_subroutine(
        tree, "print_hot_message", ["temperature"], procedure=True, issues=issues
    )
    cold = _require_subroutine(
        tree, "print_cold_message", ["temperature"], procedure=True, issues=issues
    )
    branches = _main_ifs(tree)
    if len(branches) != 1 or not branches[0].orelse:
        issues.append(
            "Keep the if / else in the main code, with one procedure call in each branch."
        )
        return issues
    issues.extend(_ex4_branch_issues(tree, branches[0]))
    _require_print_message(
        hot,
        "Temperature: ",
        "print_hot_message must print the temperature line.",
        issues,
    )
    _require_print_message(
        hot,
        "Wear sunscreen and drink plenty of water",
        "print_hot_message must print the hot-weather advice.",
        issues,
    )
    _require_print_message(
        cold,
        "Temperature: ",
        "print_cold_message must print the temperature line.",
        issues,
    )
    _require_print_message(
        cold,
        "Wear a warm coat",
        "print_cold_message must print the cold-weather advice.",
        issues,
    )
    return issues


def _ex4_branch_issues(tree: ast.Module, branch: ast.If) -> list[str]:
    """Check the if / else keeps one procedure call per branch."""
    issues: list[str] = []
    hot_calls = _calls_in(branch.body, "print_hot_message")
    cold_calls = _calls_in(branch.orelse, "print_cold_message")
    if len(hot_calls) != 1:
        issues.append("The if branch must call print_hot_message(temperature) once.")
    if len(cold_calls) != 1:
        issues.append("The else branch must call print_cold_message(temperature) once.")
    if _calls_in(branch.body, "print_cold_message") or _calls_in(
        branch.orelse, "print_hot_message"
    ):
        issues.append(
            "Call the hot procedure from the if branch and the cold procedure "
            "from the else branch."
        )
    _require_branch_call_counts(
        tree, ("print_hot_message", "print_cold_message"), issues
    )
    _require_branch_arguments(
        [
            (hot_calls[0] if hot_calls else None, "print_hot_message", ["temperature"]),
            (cold_calls[0] if cold_calls else None, "print_cold_message", ["temperature"]),
        ],
        issues,
    )
    if _calls_in(branch.body, "print") or _calls_in(branch.orelse, "print"):
        issues.append("Each branch calls its procedure instead of printing directly.")
    if any(_mentions(call, "Temperature: ") for call in _main_prints(tree)):
        issues.append(
            "The temperature line belongs inside both procedures, "
            "not in the main code."
        )
    return issues


# ── Exercise 5 — calculate_double ────────────────────────────────────────────


def _check_ex5(tree: ast.Module) -> list[str]:
    issues: list[str] = []
    function = _require_subroutine(
        tree, "calculate_double", ["number"], procedure=False, issues=issues
    )
    calls = _require_calls(
        tree,
        "calculate_double",
        count=1,
        issues=issues,
        arguments=["number"],
    )
    if len(calls) == 1:
        stored = [
            node
            for node in _nodes_outside_functions(tree)
            if isinstance(node, ast.Assign)
            and node.value is calls[0]
            and any(
                isinstance(target, ast.Name) and target.id == "doubled_number"
                for target in node.targets
            )
        ]
        if not stored:
            issues.append(
                "Store the returned value in doubled_number, then print that variable."
            )
    _require_only_within(
        _binops(tree, ast.Mult, constant=2),
        function,
        count=1,
        message="Work out number * 2 exactly once, inside calculate_double.",
        issues=issues,
    )
    main_prints = _main_prints(tree)
    if len(main_prints) != 1 or not _mentions(main_prints[0], "Double "):
        issues.append("The main code keeps the single 'Double ... is ...' print.")
    return issues


# ── Exercise 6 — length conversions ──────────────────────────────────────────


def _check_ex6(tree: ast.Module) -> list[str]:
    issues: list[str] = []
    metres = _require_subroutine(
        tree, "calculate_metres", ["length"], procedure=False, issues=issues
    )
    millimetres = _require_subroutine(
        tree, "calculate_millimetres", ["length"], procedure=False, issues=issues
    )
    for name in ("calculate_metres", "calculate_millimetres"):
        _require_calls(tree, name, count=1, issues=issues, arguments=["length"])
    _require_only_within(
        _binops(tree, ast.Div, constant=100),
        metres,
        count=1,
        message="Work out length / 100 exactly once, inside calculate_metres.",
        issues=issues,
    )
    _require_only_within(
        _binops(tree, ast.Mult, constant=10),
        millimetres,
        count=1,
        message="Work out length * 10 exactly once, inside calculate_millimetres.",
        issues=issues,
    )
    main_prints = _main_prints(tree)
    if sum(1 for call in main_prints if _mentions(call, " metres")) != 1:
        issues.append("The main code keeps the metres print line.")
    if sum(1 for call in main_prints if _mentions(call, " millimetres")) != 1:
        issues.append("The main code keeps the millimetres print line.")
    return issues


# ── Exercise 7 — calculate_answer in a loop ──────────────────────────────────


def _check_ex7(tree: ast.Module) -> list[str]:
    issues: list[str] = []
    function = _require_subroutine(
        tree, "calculate_answer", ["number", "multiplier"], procedure=False, issues=issues
    )
    loops = _main_loops(tree)
    loop_calls = _calls_in(loops[0].body, "calculate_answer") if loops else []
    if len(loops) != 1:
        issues.append("Keep one for loop in the main code.")
    if len(_calls(tree, "calculate_answer")) != 1 or len(loop_calls) != 1:
        issues.append("Call calculate_answer once on each lap of the for loop.")
    elif loop_calls:
        _require_arguments(
            loop_calls[0], "calculate_answer", ["number", "multiplier"], issues
        )
    _require_only_within(
        _binops(tree, ast.Mult),
        function,
        count=1,
        message="Work out number * multiplier exactly once, inside calculate_answer.",
        issues=issues,
    )
    if loops:
        loop_prints = _calls_in(loops[0].body, "print")
        if len(loop_prints) != 1 or not _mentions(loop_prints[0], " x "):
            issues.append("The main code still prints one table line on each lap.")
    return issues


# ── Exercise 8 — cinema ticket functions ─────────────────────────────────────


def _check_ex8(tree: ast.Module) -> list[str]:
    issues: list[str] = []
    child = _require_subroutine(
        tree,
        "calculate_child_total",
        ["number_of_tickets"],
        procedure=False,
        issues=issues,
    )
    adult = _require_subroutine(
        tree,
        "calculate_adult_total",
        ["number_of_tickets"],
        procedure=False,
        issues=issues,
    )
    branches = _main_ifs(tree)
    if len(branches) != 1 or not branches[0].orelse:
        issues.append(
            "Keep the if / else in the main code, with one function call in each branch."
        )
        return issues
    issues.extend(_ex8_branch_issues(tree, branches[0]))
    if child is not None and _assigned_constant(child, "ticket_price") != _CHILD_TICKET_PRICE:
        issues.append("calculate_child_total must set ticket_price = 5.")
    if adult is not None and _assigned_constant(adult, "ticket_price") != _ADULT_TICKET_PRICE:
        issues.append("calculate_adult_total must set ticket_price = 9.")
    main_constants = _main_int_constants(tree)
    if _CHILD_TICKET_PRICE in main_constants or _ADULT_TICKET_PRICE in main_constants:
        issues.append("The ticket prices belong inside the functions, not the main code.")
    multiplications = _binops(tree, ast.Mult)
    if (
        child is None
        or adult is None
        or len(multiplications) != _TICKET_FUNCTION_COUNT
        or not all(
            _within(child, operation) or _within(adult, operation)
            for operation in multiplications
        )
    ):
        issues.append(
            "The ticket multiplication must happen once inside each function."
        )
    main_prints = _main_prints(tree)
    if sum(1 for call in main_prints if _mentions(call, "Total: £")) != 1:
        issues.append("The main code still prints the total once after the if / else.")
    return issues


def _ex8_branch_issues(tree: ast.Module, branch: ast.If) -> list[str]:
    """Check the if / else keeps one function call per branch."""
    issues: list[str] = []
    child_calls = _calls_in(branch.body, "calculate_child_total")
    adult_calls = _calls_in(branch.orelse, "calculate_adult_total")
    if len(child_calls) != 1:
        issues.append("The if branch must call calculate_child_total once.")
    if len(adult_calls) != 1:
        issues.append("The else branch must call calculate_adult_total once.")
    if _calls_in(branch.body, "calculate_adult_total") or _calls_in(
        branch.orelse, "calculate_child_total"
    ):
        issues.append(
            "Call the child function for under-13s and the adult function otherwise."
        )
    _require_branch_call_counts(
        tree, ("calculate_child_total", "calculate_adult_total"), issues
    )
    _require_branch_arguments(
        [
            (
                child_calls[0] if child_calls else None,
                "calculate_child_total",
                ["number_of_tickets"],
            ),
            (
                adult_calls[0] if adult_calls else None,
                "calculate_adult_total",
                ["number_of_tickets"],
            ),
        ],
        issues,
    )
    return issues


# ── Exercise 9 — function then procedure ─────────────────────────────────────


def _check_ex9(tree: ast.Module) -> list[str]:
    issues: list[str] = []
    total = _require_subroutine(
        tree, "calculate_total", ["price", "quantity"], procedure=False, issues=issues
    )
    receipt = _require_subroutine(
        tree, "print_receipt", ["total_price"], procedure=True, issues=issues
    )
    _require_calls(
        tree,
        "calculate_total",
        count=1,
        issues=issues,
        arguments=["price", "quantity"],
    )
    _require_calls(
        tree,
        "print_receipt",
        count=1,
        issues=issues,
        arguments=["total_price"],
    )
    _require_only_within(
        _binops(tree, ast.Mult),
        total,
        count=1,
        message="Work out price * quantity exactly once, inside calculate_total.",
        issues=issues,
    )
    if receipt is not None and not any(
        _mentions(call, "Total: £") for call in _prints(receipt)
    ):
        issues.append("print_receipt must print the total line.")
    if any(_mentions(call, "Total: £") for call in _main_prints(tree)):
        issues.append(
            "The receipt print line must happen only inside print_receipt."
        )
    return issues


# ── Exercise 10 — points function and round procedure in a loop ──────────────


def _check_ex10(tree: ast.Module) -> list[str]:
    issues: list[str] = []
    points = _require_subroutine(
        tree, "calculate_points", ["number_correct"], procedure=False, issues=issues
    )
    result = _require_subroutine(
        tree,
        "print_round_result",
        ["round_number", "points"],
        procedure=True,
        issues=issues,
    )
    loops = _main_loops(tree)
    if len(loops) != 1:
        issues.append("Keep one for loop in the main code.")
        return issues
    loop_body = loops[0].body
    point_calls = _calls_in(loop_body, "calculate_points")
    result_calls = _calls_in(loop_body, "print_round_result")
    if len(_calls(tree, "calculate_points")) != 1 or len(point_calls) != 1:
        issues.append("Call calculate_points once on each lap of the for loop.")
    elif point_calls:
        _require_arguments(point_calls[0], "calculate_points", ["number_correct"], issues)
    if len(_calls(tree, "print_round_result")) != 1 or len(result_calls) != 1:
        issues.append("Call print_round_result once on each lap of the for loop.")
    elif result_calls:
        _require_arguments(
            result_calls[0], "print_round_result", ["round_number", "points"], issues
        )
    _require_only_within(
        _binops(tree, ast.Mult, constant=10),
        points,
        count=1,
        message="Work out number_correct * 10 exactly once, inside calculate_points.",
        issues=issues,
    )
    if result is not None and not any(
        _mentions(call, "Round ") for call in _prints(result)
    ):
        issues.append("print_round_result must print the round line.")
    if any(_mentions(call, "Round ") for call in _main_prints(tree)):
        issues.append(
            "The round print line must happen only inside print_round_result."
        )
    return issues


_CHECKS = {
    1: _check_ex1,
    2: _check_ex2,
    3: _check_ex3,
    4: _check_ex4,
    5: _check_ex5,
    6: _check_ex6,
    7: _check_ex7,
    8: _check_ex8,
    9: _check_ex9,
    10: _check_ex10,
}
