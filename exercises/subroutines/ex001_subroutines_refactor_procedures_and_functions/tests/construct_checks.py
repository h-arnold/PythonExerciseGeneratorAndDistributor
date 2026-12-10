"""AST helpers shared by the ex001 refactor pytest suite and student checker.

Every part of this refactor exercise must keep the original output *and*
produce the prescribed subroutine structure. The original student code already
prints the right output, so the structural checks are the primary signal. They
live here so the pytest suite and ``student_checker_support.py`` apply exactly
the same rules.
"""

from __future__ import annotations

import ast


def _line(node: ast.AST) -> str:
    return str(getattr(node, "lineno", "?"))


def _is_named_call(node: ast.AST, name: str) -> bool:
    return (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == name
    )


def _contains(parent: ast.AST, child: ast.AST) -> bool:
    return any(node is child for node in ast.walk(parent))


def _in_nodes(nodes: list[ast.AST], node: ast.AST) -> bool:
    return any(candidate is node for candidate in nodes)


def function_defs(tree: ast.AST) -> list[ast.FunctionDef]:
    """Return every function definition in *tree*."""
    return [node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)]


def find_function(tree: ast.AST, name: str) -> ast.FunctionDef | None:
    """Return the function definition called *name*, or ``None``."""
    for node in function_defs(tree):
        if node.name == name:
            return node
    return None


def param_names(fn: ast.FunctionDef) -> list[str]:
    """Return the positional parameter names of *fn*."""
    return [argument.arg for argument in fn.args.args]


def calls_to(tree: ast.AST, name: str) -> list[ast.Call]:
    """Return every call to *name* in *tree*."""
    return [node for node in ast.walk(tree) if _is_named_call(node, name)]


def prints_in(node: ast.AST) -> list[ast.Call]:
    """Return every ``print()`` call inside *node*."""
    return [child for child in ast.walk(node) if _is_named_call(child, "print")]


def has_return(fn: ast.FunctionDef) -> bool:
    """Return True when *fn* contains a ``return`` statement."""
    return any(isinstance(node, ast.Return) for node in ast.walk(fn))


def for_loops(node: ast.AST) -> list[ast.For]:
    """Return every ``for`` loop inside *node*."""
    return [child for child in ast.walk(node) if isinstance(child, ast.For)]


def while_loops(node: ast.AST) -> list[ast.While]:
    """Return every ``while`` loop inside *node*."""
    return [child for child in ast.walk(node) if isinstance(child, ast.While)]


def main_body_statements(tree: ast.Module) -> list[ast.stmt]:
    """Return the top-level statements that are not function definitions."""
    return [statement for statement in tree.body if not isinstance(statement, ast.FunctionDef)]


def main_body_nodes(tree: ast.Module) -> list[ast.AST]:
    """Return every AST node in the main program (outside function definitions)."""
    nodes: list[ast.AST] = []
    for statement in main_body_statements(tree):
        nodes.extend(ast.walk(statement))
    return nodes


def main_scope(tree: ast.Module) -> ast.Module:
    """Return a synthetic module containing only the main-program statements."""
    return ast.Module(body=main_body_statements(tree), type_ignores=[])


def calls_in_main(tree: ast.Module, name: str) -> list[ast.Call]:
    """Return calls to *name* that sit in the main program, not in a subroutine."""
    main_nodes = main_body_nodes(tree)
    return [call for call in calls_to(tree, name) if _in_nodes(main_nodes, call)]


def _in_any_loop(tree: ast.Module, call: ast.Call) -> bool:
    loops = [*for_loops(tree), *while_loops(tree)]
    return any(_contains(loop, call) for loop in loops)


def calls_inside_loops(tree: ast.Module, name: str) -> list[ast.Call]:
    """Return calls to *name* that sit inside a loop."""
    return [call for call in calls_in_main(tree, name) if _in_any_loop(tree, call)]


def calls_outside_loops(tree: ast.Module, name: str) -> list[ast.Call]:
    """Return main-program calls to *name* that sit outside every loop."""
    return [call for call in calls_in_main(tree, name) if not _in_any_loop(tree, call)]


def string_constants(node: ast.AST) -> set[str]:
    """Return every string constant inside *node*."""
    return {
        child.value
        for child in ast.walk(node)
        if isinstance(child, ast.Constant) and isinstance(child.value, str)
    }


def binops(node: ast.AST, op_type: type[ast.operator]) -> list[ast.BinOp]:
    """Return binary operations of *op_type* inside *node*."""
    return [
        child
        for child in ast.walk(node)
        if isinstance(child, ast.BinOp) and isinstance(child.op, op_type)
    ]


def subtractions(node: ast.AST) -> list[ast.AST]:
    """Return ``a - b`` and ``a -= b`` nodes inside *node*.

    Students may write the discount as either form; both are a subtraction.
    """
    return [
        child
        for child in ast.walk(node)
        if (
            isinstance(child, ast.BinOp)
            and isinstance(child.op, ast.Sub)
        )
        or (isinstance(child, ast.AugAssign) and isinstance(child.op, ast.Sub))
    ]


def binop_with_constant(node: ast.AST, op_type: type[ast.operator], value: object) -> bool:
    """Return True when an *op_type* operation in *node* uses the literal *value*."""
    for operation in binops(node, op_type):
        for operand in (operation.left, operation.right):
            if isinstance(operand, ast.Constant) and operand.value == value:
                return True
    return False


def compare_with_constant(node: ast.AST, op_type: type[ast.cmpop], value: object) -> bool:
    """Return True when a comparison in *node* uses *op_type* against *value*."""
    for child in ast.walk(node):
        if not isinstance(child, ast.Compare):
            continue
        for operation, comparator in zip(child.ops, child.comparators):
            if (
                isinstance(operation, op_type)
                and isinstance(comparator, ast.Constant)
                and comparator.value == value
            ):
                return True
    return False


def _has_named_call_in(nodes: list[ast.AST], name: str) -> bool:
    return any(_is_named_call(node, name) for node in nodes)


def _top_level_statement_containing(tree: ast.Module, name: str) -> list[int]:
    """Return indices of main-program statements containing a call to *name*."""
    return [
        index
        for index, statement in enumerate(tree.body)
        if not isinstance(statement, ast.FunctionDef)
        and _has_named_call_in(list(ast.walk(statement)), name)
    ]


def structure_errors(part: int, tree: ast.Module) -> list[str]:
    """Return every way the refactored structure for *part* is wrong."""
    return _CHECKS[part](tree)


def part12_function_name(tree: ast.Module) -> str | None:
    """Return the name of the single returning function in exercise 12."""
    returning = [fn for fn in function_defs(tree) if has_return(fn)]
    if len(returning) == 1:
        return returning[0].name
    return None


# ---------------------------------------------------------------------------
# Per-part structure checks
# ---------------------------------------------------------------------------


def _check_part1(tree: ast.Module) -> list[str]:
    errors: list[str] = []
    fn = find_function(tree, "print_bar")
    loops = for_loops(tree)
    if fn is None:
        errors.append("Define a procedure called print_bar(label, amount).")
    else:
        if param_names(fn) != ["label", "amount"]:
            errors.append("print_bar must take the parameters (label, amount).")
        if has_return(fn):
            errors.append("print_bar is a procedure, so it must not use return.")
        if not for_loops(fn):
            errors.append("The bar-building for loop must be inside print_bar.")
    if len(loops) != 1:
        errors.append("Keep exactly one for loop — the one that builds the bar.")
    elif fn is not None and not _contains(fn, loops[0]):
        errors.append("The bar-building for loop must appear only inside print_bar.")
    if len(calls_to(tree, "print_bar")) != 3:
        errors.append("Call print_bar three times, once for each fruit.")
    return errors


def _check_part2(tree: ast.Module) -> list[str]:
    errors: list[str] = []
    fn = find_function(tree, "print_total")
    main_nodes = main_body_nodes(tree)
    main = main_scope(tree)
    if fn is None:
        errors.append("Define a procedure called print_total(label, total).")
    else:
        if param_names(fn) != ["label", "total"]:
            errors.append("print_total must take the parameters (label, total).")
        if has_return(fn):
            errors.append("print_total is a procedure, so it must not use return.")
        if not any("total" in text for text in string_constants(fn)):
            errors.append("Print the total line inside print_total.")
        if not any(isinstance(node, ast.If) for node in ast.walk(fn)):
            errors.append("Put the above-target check inside print_total.")
        if for_loops(fn):
            errors.append("The two for loops stay in the main program, not in print_total.")
    if any("total" in text for text in string_constants(main)):
        errors.append("The total line must only be printed inside print_total.")
    if any(isinstance(node, ast.If) for node in main_nodes):
        errors.append("The above-target check must only be inside print_total.")
    if len(for_loops(tree)) != 2:
        errors.append("Keep both for loops, one for weekday and one for weekend.")
    loop_indices = [
        index for index, statement in enumerate(tree.body) if isinstance(statement, ast.For)
    ]
    call_indices = sorted(_top_level_statement_containing(tree, "print_total"))
    if len(loop_indices) != 2:
        errors.append("Keep both for loops, one for weekday and one for weekend.")
    if len(call_indices) != 2:
        errors.append("Call print_total once after each loop.")
    elif not all(call > loop for loop, call in zip(loop_indices, call_indices)):
        errors.append("Call print_total after each loop, not inside it.")
    return errors


def _check_part3(tree: ast.Module) -> list[str]:
    errors: list[str] = []
    fn = find_function(tree, "print_advice")
    main_nodes = main_body_nodes(tree)
    main = main_scope(tree)
    main_strings = string_constants(main)
    advice_strings = (
        "Warning: too hot",
        "Open the window",
        "Warning: too cold",
        "Close the window",
        "Temperature is comfortable",
    )
    if fn is None:
        errors.append("Define a procedure called print_advice(temperature).")
    else:
        if param_names(fn) != ["temperature"]:
            errors.append("print_advice must take the parameter (temperature).")
        if has_return(fn):
            errors.append("print_advice is a procedure, so it must not use return.")
        for text in advice_strings:
            if text not in string_constants(fn):
                errors.append(f"Print {text!r} inside print_advice.")
            if text in main_strings:
                errors.append(f"{text!r} must only be printed inside print_advice.")
        if not compare_with_constant(fn, ast.Gt, 25):
            errors.append("Put the > 25 boundary inside print_advice.")
        if not compare_with_constant(fn, ast.Lt, 15):
            errors.append("Put the < 15 boundary inside print_advice.")
    if any(isinstance(node, ast.If) for node in main_nodes):
        errors.append("The advice decisions must only be inside print_advice.")
    if not any(isinstance(node, ast.For) for node in main_nodes):
        errors.append("Keep the for loop in the main program.")
    if not binops(main, ast.Div):
        errors.append("Keep the mean calculation in the main program.")
    inside = calls_inside_loops(tree, "print_advice")
    outside = calls_outside_loops(tree, "print_advice")
    if len(calls_in_main(tree, "print_advice")) != 2:
        errors.append("Call print_advice once inside the loop and once after the mean.")
    if len(inside) != 1:
        errors.append("Call print_advice(temperature) once inside the loop.")
    if len(outside) != 1:
        errors.append("Call print_advice(average) once after the average line.")
    if inside and not (
        len(inside[0].args) == 1 and isinstance(inside[0].args[0], ast.Name)
    ):
        errors.append("Pass the current temperature variable to print_advice inside the loop.")
    if outside and not (
        len(outside[0].args) == 1
        and isinstance(outside[0].args[0], ast.Name)
        and outside[0].args[0].id == "average"
    ):
        errors.append("Pass average to print_advice after the average line.")
    return errors


def _check_part4(tree: ast.Module) -> list[str]:
    errors: list[str] = []
    fn = find_function(tree, "print_grade")
    main_nodes = main_body_nodes(tree)
    main = main_scope(tree)
    if fn is None:
        errors.append("Define a procedure called print_grade(mark).")
    else:
        if param_names(fn) != ["mark"]:
            errors.append("print_grade must take the parameter (mark).")
        if has_return(fn):
            errors.append("print_grade is a procedure, so it must not use return.")
        for boundary in (70, 60, 50):
            if not compare_with_constant(fn, ast.GtE, boundary):
                errors.append(f"Put the >= {boundary} boundary inside print_grade.")
        if not prints_in(fn):
            errors.append("Print the grade line inside print_grade.")
    if any(isinstance(node, ast.If) for node in main_nodes):
        errors.append("The grade decision must only be inside print_grade.")
    if any("grade" in text for text in string_constants(main)):
        errors.append("The grade line must only be printed inside print_grade.")
    if len(for_loops(tree)) != 2:
        errors.append("Keep both for loops, one for each class.")
    calls = calls_in_main(tree, "print_grade")
    if len(calls) != 2:
        errors.append("Call print_grade once inside each loop.")
    elif len(calls_inside_loops(tree, "print_grade")) != 2:
        errors.append("Call print_grade inside each loop, in place of the decision.")
    return errors


def _check_part5(tree: ast.Module) -> list[str]:
    errors: list[str] = []
    fn = find_function(tree, "read_length")
    main_nodes = main_body_nodes(tree)
    main = main_scope(tree)
    main_strings = string_constants(main)
    if fn is None:
        errors.append("Define a function called read_length().")
    else:
        if param_names(fn) != []:
            errors.append("read_length must take no parameters.")
        if not has_return(fn):
            errors.append("read_length must return the length entered.")
        if not prints_in(fn):
            errors.append("Print the prompt inside read_length.")
        if not any(_is_named_call(node, "input") for node in ast.walk(fn)):
            errors.append("Read the value with input() inside read_length.")
        if not any(_is_named_call(node, "int") for node in ast.walk(fn)):
            errors.append("Cast the entered length with int() inside read_length.")
    if any(_is_named_call(node, "input") for node in main_nodes):
        errors.append("The input() call must only appear inside read_length.")
    if any(_is_named_call(node, "int") for node in main_nodes):
        errors.append("The int() cast must only appear inside read_length.")
    if "Enter a length (-1 to stop):" in main_strings:
        errors.append("The prompt must only be printed inside read_length.")
    while_statements = [statement for statement in tree.body if isinstance(statement, ast.While)]
    if not while_statements:
        errors.append("Keep the while loop in the main program.")
    calls = calls_in_main(tree, "read_length")
    if len(calls) != 2:
        errors.append("Call read_length once before the loop and once at the end of its body.")
    if not while_statements:
        return errors
    while_statement = while_statements[0]
    while_index = tree.body.index(while_statement)
    before_nodes: list[ast.AST] = []
    for statement in tree.body[:while_index]:
        before_nodes.extend(ast.walk(statement))
    if not _has_named_call_in(before_nodes, "read_length"):
        errors.append("Call read_length once before the while loop starts.")
    if not _has_named_call_in(list(ast.walk(while_statement.body[-1])), "read_length"):
        errors.append("Call read_length at the end of the while loop body.")
    return errors


def _check_part6(tree: ast.Module) -> list[str]:
    errors: list[str] = []
    fn = find_function(tree, "convert_to_fahrenheit")
    main_nodes = main_body_nodes(tree)
    main = main_scope(tree)
    if fn is None:
        errors.append("Define a function called convert_to_fahrenheit(celsius).")
    else:
        if param_names(fn) != ["celsius"]:
            errors.append("convert_to_fahrenheit must take the parameter (celsius).")
        if not has_return(fn):
            errors.append("convert_to_fahrenheit must return the Fahrenheit value.")
        if prints_in(fn):
            errors.append("convert_to_fahrenheit must not print anything.")
        for operation, value in ((ast.Mult, 9), (ast.Div, 5), (ast.Add, 32)):
            if not binop_with_constant(fn, operation, value):
                errors.append(
                    f"Put the calculation step using {value} inside convert_to_fahrenheit."
                )
            if binop_with_constant(main, operation, value):
                errors.append(
                    f"The calculation using {value} must only happen inside "
                    "convert_to_fahrenheit."
                )
    if not any(isinstance(node, ast.For) for node in main_nodes):
        errors.append("Keep the for loop in the main program.")
    if not binops(main, ast.Div):
        errors.append("Keep the mean calculation in the main program.")
    inside = calls_inside_loops(tree, "convert_to_fahrenheit")
    outside = calls_outside_loops(tree, "convert_to_fahrenheit")
    if len(calls_in_main(tree, "convert_to_fahrenheit")) != 2:
        errors.append("Call convert_to_fahrenheit inside the loop and once after it.")
    if len(inside) != 1:
        errors.append("Call convert_to_fahrenheit once inside the loop.")
    elif not (
        len(inside[0].args) == 1 and isinstance(inside[0].args[0], ast.Name)
    ):
        errors.append("Pass the current Celsius reading to convert_to_fahrenheit.")
    if len(outside) != 1:
        errors.append("Call convert_to_fahrenheit(average) once after the loop.")
    if outside and not (
        len(outside[0].args) == 1
        and isinstance(outside[0].args[0], ast.Name)
        and outside[0].args[0].id == "average"
    ):
        errors.append("Pass average to convert_to_fahrenheit after the loop.")
    return errors


def _check_part7(tree: ast.Module) -> list[str]:
    errors: list[str] = []
    fn = find_function(tree, "calculate_calories")
    if fn is None:
        errors.append("Define a function called calculate_calories(minutes, calories_per_minute).")
    else:
        if param_names(fn) != ["minutes", "calories_per_minute"]:
            errors.append(
                "calculate_calories must take the parameters "
                "(minutes, calories_per_minute)."
            )
        if not has_return(fn):
            errors.append("calculate_calories must return the calories.")
        if prints_in(fn):
            errors.append("calculate_calories must not print anything.")
    multiplications = binops(tree, ast.Mult)
    if len(multiplications) != 1:
        errors.append("The multiplication must happen in one place only, inside the function.")
    elif fn is None or not _contains(fn, multiplications[0]):
        errors.append("The multiplication must happen inside calculate_calories.")
    if len(for_loops(tree)) != 2:
        errors.append("Keep both for loops and their running totals.")
    calls = calls_in_main(tree, "calculate_calories")
    if len(calls) != 2:
        errors.append("Call calculate_calories once in each loop.")
    elif len(calls_inside_loops(tree, "calculate_calories")) != 2:
        errors.append("Call calculate_calories inside both loops.")
    constants = {
        argument.value
        for call in calls
        for argument in call.args
        if isinstance(argument, ast.Constant)
    }
    if 11 not in constants:
        errors.append("Call calculate_calories with 11 in the running loop.")
    if 4 not in constants:
        errors.append("Call calculate_calories with 4 in the walking loop.")
    return errors


def _check_part8(tree: ast.Module) -> list[str]:
    errors: list[str] = []
    fn = find_function(tree, "calculate_final_cost")
    main_nodes = main_body_nodes(tree)
    main = main_scope(tree)
    if fn is None:
        errors.append(
            "Define a function called calculate_final_cost(quantity, price_per_ticket)."
        )
    else:
        if param_names(fn) != ["quantity", "price_per_ticket"]:
            errors.append(
                "calculate_final_cost must take the parameters "
                "(quantity, price_per_ticket)."
            )
        if not has_return(fn):
            errors.append("calculate_final_cost must return the final cost.")
        if prints_in(fn):
            errors.append("calculate_final_cost must not print anything.")
        if not binops(fn, ast.Mult):
            errors.append("Put the multiplication inside calculate_final_cost.")
        if not compare_with_constant(fn, ast.GtE, 50):
            errors.append("Put the >= 50 discount test inside calculate_final_cost.")
        if not subtractions(fn):
            errors.append("Put the discount subtraction inside calculate_final_cost.")
    if binops(main, ast.Mult):
        errors.append("The multiplication must only happen inside calculate_final_cost.")
    if compare_with_constant(main, ast.GtE, 50):
        errors.append("The >= 50 test must only happen inside calculate_final_cost.")
    if subtractions(main):
        errors.append("The subtraction must only happen inside calculate_final_cost.")
    if len(for_loops(tree)) != 2:
        errors.append("Keep both for loops and their totals.")
    calls = calls_in_main(tree, "calculate_final_cost")
    if len(calls) != 2:
        errors.append("Call calculate_final_cost once in each loop.")
    elif len(calls_inside_loops(tree, "calculate_final_cost")) != 2:
        errors.append("Call calculate_final_cost inside both loops.")
    return errors


def _check_part9(tree: ast.Module) -> list[str]:
    errors: list[str] = []
    fn = find_function(tree, "calculate_order_total")
    procedure = find_function(tree, "print_receipt_line")
    main_nodes = main_body_nodes(tree)
    main = main_scope(tree)
    if fn is None:
        errors.append("Define a function called calculate_order_total(quantity, price_per_item).")
    else:
        if param_names(fn) != ["quantity", "price_per_item"]:
            errors.append(
                "calculate_order_total must take the parameters "
                "(quantity, price_per_item)."
            )
        if not has_return(fn):
            errors.append("calculate_order_total must return the line total.")
        if prints_in(fn):
            errors.append("calculate_order_total must not print anything.")
        if not binops(fn, ast.Mult):
            errors.append("Put the multiplication inside calculate_order_total.")
    if procedure is None:
        errors.append("Define a procedure called print_receipt_line(item, line_total).")
    else:
        if param_names(procedure) != ["item", "line_total"]:
            errors.append(
                "print_receipt_line must take the parameters (item, line_total)."
            )
        if has_return(procedure):
            errors.append("print_receipt_line is a procedure, so it must not use return.")
        if not prints_in(procedure):
            errors.append("Print the receipt line inside print_receipt_line.")
    if binops(main, ast.Mult):
        errors.append("The multiplication must only happen inside calculate_order_total.")
    if not any(isinstance(node, ast.For) for node in main_nodes):
        errors.append("Keep the for loop in the main program.")
    for name in ("calculate_order_total", "print_receipt_line"):
        calls = calls_in_main(tree, name)
        if len(calls) != 1:
            errors.append(f"Call {name} once inside the loop.")
        elif len(calls_inside_loops(tree, name)) != 1:
            errors.append(f"Call {name} inside the loop.")
    return errors


def _check_part10(tree: ast.Module) -> list[str]:
    errors: list[str] = []
    fn = find_function(tree, "calculate_percentage")
    procedure = find_function(tree, "print_result")
    main_nodes = main_body_nodes(tree)
    main = main_scope(tree)
    if fn is None:
        errors.append("Define a function called calculate_percentage(marks, total_marks).")
    else:
        if param_names(fn) != ["marks", "total_marks"]:
            errors.append(
                "calculate_percentage must take the parameters (marks, total_marks)."
            )
        if not has_return(fn):
            errors.append("calculate_percentage must return the percentage.")
        if prints_in(fn):
            errors.append("calculate_percentage must not print anything.")
        if not binops(fn, ast.Div):
            errors.append("Put the division inside calculate_percentage.")
        if not binop_with_constant(fn, ast.Mult, 100):
            errors.append("Put the multiplication by 100 inside calculate_percentage.")
    if procedure is None:
        errors.append("Define a procedure called print_result(student_name, percentage).")
    else:
        if param_names(procedure) != ["student_name", "percentage"]:
            errors.append(
                "print_result must take the parameters (student_name, percentage)."
            )
        if has_return(procedure):
            errors.append("print_result is a procedure, so it must not use return.")
        if not prints_in(procedure):
            errors.append("Print the pass or fail line inside print_result.")
    if binops(main, ast.Div):
        errors.append("The division must only happen inside calculate_percentage.")
    if binop_with_constant(main, ast.Mult, 100):
        errors.append("The multiplication by 100 must only happen inside calculate_percentage.")
    if not any(isinstance(node, ast.For) for node in main_nodes):
        errors.append("Keep the for loop in the main program.")
    for name in ("calculate_percentage", "print_result"):
        calls = calls_in_main(tree, name)
        if len(calls) != 1:
            errors.append(f"Call {name} once inside the loop.")
        elif len(calls_inside_loops(tree, name)) != 1:
            errors.append(f"Call {name} inside the loop.")
    return errors


def _check_part11(tree: ast.Module) -> list[str]:
    errors: list[str] = []
    fn = find_function(tree, "is_busy")
    procedure = find_function(tree, "print_gate_status")
    main_nodes = main_body_nodes(tree)
    main = main_scope(tree)
    if fn is None:
        errors.append("Define a function called is_busy(attendees).")
    else:
        if param_names(fn) != ["attendees"]:
            errors.append("is_busy must take the parameter (attendees).")
        if not has_return(fn):
            errors.append("is_busy must return a boolean.")
        if prints_in(fn):
            errors.append("is_busy must not print anything.")
        if not compare_with_constant(fn, ast.Gt, 500):
            errors.append("Put the > 500 comparison inside is_busy.")
    if procedure is None:
        errors.append("Define a procedure called print_gate_status(gate_number, busy).")
    else:
        if param_names(procedure) != ["gate_number", "busy"]:
            errors.append("print_gate_status must take the parameters (gate_number, busy).")
        if has_return(procedure):
            errors.append("print_gate_status is a procedure, so it must not use return.")
        if not prints_in(procedure):
            errors.append("Print the gate status inside print_gate_status.")
    if compare_with_constant(main, ast.Gt, 500):
        errors.append("The > 500 comparison must only happen inside is_busy.")
    if not any(isinstance(node, ast.For) for node in main_nodes):
        errors.append("Keep the for loop in the main program.")
    stores_result = any(
        isinstance(node, ast.Assign)
        and any(isinstance(target, ast.Name) and target.id == "busy" for target in node.targets)
        and _is_named_call(node.value, "is_busy")
        for node in main_nodes
    )
    if not stores_result:
        errors.append("Store the value returned by is_busy in busy.")
    for name in ("is_busy", "print_gate_status"):
        calls = calls_in_main(tree, name)
        if len(calls) != 1:
            errors.append(f"Call {name} once inside the loop.")
        elif len(calls_inside_loops(tree, name)) != 1:
            errors.append(f"Call {name} inside the loop.")
    return errors


def _check_part12(tree: ast.Module) -> list[str]:
    errors: list[str] = []
    definitions = function_defs(tree)
    main_nodes = main_body_nodes(tree)
    main = main_scope(tree)
    main_strings = string_constants(main)
    returning = [fn for fn in definitions if has_return(fn)]
    procedures = [fn for fn in definitions if not has_return(fn)]
    if len(definitions) != 2:
        errors.append("Define exactly two subroutines: one function and one procedure.")
    if len(returning) != 1:
        errors.append("Exactly one subroutine must be a function that returns a value.")
    if len(procedures) != 1:
        errors.append("Exactly one subroutine must be a procedure with no return.")
    if len(returning) == 1 and len(procedures) == 1:
        fn = returning[0]
        procedure = procedures[0]
        if len(param_names(fn)) != 1:
            errors.append("The function must take one parameter: the weight in kilograms.")
        if prints_in(fn):
            errors.append("The function must print nothing.")
        if not binop_with_constant(fn, ast.Mult, 2.2):
            errors.append("Put the * 2.2 conversion inside the function.")
        if binop_with_constant(main, ast.Mult, 2.2):
            errors.append("The * 2.2 conversion must only happen inside the function.")
        if not any("pounds" in text for text in string_constants(procedure)):
            errors.append("The procedure must print the pounds line.")
        if "Warning: heavy item" not in string_constants(procedure):
            errors.append("The procedure must print the heavy-item warning.")
        if not any(isinstance(node, ast.If) for node in ast.walk(procedure)):
            errors.append("Put the heavy-item decision inside the procedure.")
        if not compare_with_constant(procedure, ast.Gt, 50):
            errors.append("Put the > 50 test inside the procedure.")
        if any("pounds" in text for text in main_strings):
            errors.append("The pounds line must only be printed by the procedure.")
        if "Warning: heavy item" in main_strings:
            errors.append("The heavy-item warning must only be printed by the procedure.")
        if any(isinstance(node, ast.If) for node in main_nodes):
            errors.append("The heavy-item decision must only be inside the procedure.")
        stored_names = {
            target.id
            for node in main_nodes
            if isinstance(node, ast.Assign)
            and _is_named_call(node.value, fn.name)
            for target in node.targets
            if isinstance(target, ast.Name)
        }
        if not stored_names:
            errors.append("Store the value returned by the function before passing it on.")
        procedure_calls = calls_in_main(tree, procedure.name)
        if not any(
            any(isinstance(argument, ast.Name) and argument.id in stored_names for argument in call.args)
            for call in procedure_calls
        ):
            errors.append("Pass the stored pounds value to the procedure.")
        for subroutine in (fn, procedure):
            calls = calls_in_main(tree, subroutine.name)
            if len(calls) != 1:
                errors.append(f"Call {subroutine.name} once inside the while loop.")
            elif len(calls_inside_loops(tree, subroutine.name)) != 1:
                errors.append(f"Call {subroutine.name} inside the while loop.")
    if not any(isinstance(node, ast.While) for node in main_nodes):
        errors.append("Keep the while loop in the main program.")
    if not binops(main, ast.Div):
        errors.append("Keep the mean calculation in the main program.")
    return errors


_CHECKS = {
    1: _check_part1,
    2: _check_part2,
    3: _check_part3,
    4: _check_part4,
    5: _check_part5,
    6: _check_part6,
    7: _check_part7,
    8: _check_part8,
    9: _check_part9,
    10: _check_part10,
    11: _check_part11,
    12: _check_part12,
}


__all__ = [
    "calls_in_main",
    "calls_inside_loops",
    "calls_outside_loops",
    "part12_function_name",
    "structure_errors",
]
