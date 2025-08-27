import logging

import javalang


def parse(data):
    java_ast = javalang.parse.parse(data)
    return java_ast


def convert_compilation_unit(node):
    try:
        return {
            "package": node.package.name if node.package else None,
            "imports": [imp.path for imp in node.imports] if node.imports else [],
            "class": convert_class_declaration(node.types[0]) if node.types else None
            # Assuming a single class for simplicity
        }
    except Exception as e:
        logging.error(f"Error in convert_compilation_unit: {e}")
        return None


def convert_class_declaration(node):
    return {
        "annotations": [ann.name for ann in node.annotations],
        "name": node.name,
        "modifiers": list(node.modifiers),
        "fields": [
            convert_field_declaration(field)
            for field in node.body
            if isinstance(field, javalang.tree.FieldDeclaration)
        ],
        "constructors": [
            convert_constructor_declaration(constructor)
            for constructor in node.body
            if isinstance(constructor, javalang.tree.ConstructorDeclaration)
        ],
        "methods": [
            convert_method_declaration(method)
            for method in node.body
            if isinstance(method, javalang.tree.MethodDeclaration)
        ],
    }


def convert_field_declaration(node):
    return {
        "type": node.type.name,
        "name": node.declarators[0].name,
        "modifiers": list(node.modifiers),
    }


def convert_constructor_declaration(node):
    return {
        "modifiers": list(node.modifiers),
        "name": node.name,
        "parameters": [convert_formal_parameter(param) for param in node.parameters],
        "body": [
            stmt.expression for stmt in node.body
        ],  # Simplified representation of the constructor body
    }


def convert_method_body(body):
    statements = []
    for stmt in body:
        if isinstance(stmt, javalang.tree.StatementExpression):
            statements.append(str(stmt.expression))
        elif isinstance(stmt, javalang.tree.LocalVariableDeclaration):
            statements.append(
                f"{stmt.type.name} {stmt.declarators[0].name} = {stmt.declarators[0].initializer}"
            )
        elif isinstance(stmt, javalang.tree.ReturnStatement):
            statements.append(f"return {stmt.expression}")
        # ... add more statement types as needed
    return statements


def convert_method_declaration(node):
    return {
        "annotations": [ann.name for ann in node.annotations],
        "returnType": node.return_type.name if node.return_type else None,
        "name": node.name,
        "parameters": [convert_formal_parameter(param) for param in node.parameters],
        "body": convert_method_body(node.body),
    }


def convert_formal_parameter(node):
    return {
        "annotations": [ann.name for ann in node.annotations],
        "type": node.type.name,
        "name": node.name,
    }


def convert_java_code_to_ast_json(ast):
    return convert_compilation_unit(ast)
