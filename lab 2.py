

import itertools
import re

# ---------------------------------------
# STEP 1: LOGICAL EXPRESSION PARSER
# ---------------------------------------

def tokenize(expression):
    pattern = r'\s*(<->|->|[()!&|]|[A-Za-z][A-Za-z0-9_]*)'
    tokens = re.findall(pattern, expression)

    if ''.join(tokens).replace(' ', '') != re.sub(r'\s+', '', expression):
        raise ValueError("Invalid logical expression")

    return tokens


class Parser:

    def __init__(self, expression):
        self.tokens = tokenize(expression)
        self.pos = 0

    def match(self, token):
        if self.pos < len(self.tokens):
            if self.tokens[self.pos] == token:
                self.pos += 1
                return True
        return False

    def parse(self):
        result = self.iff()

        if self.pos != len(self.tokens):
            raise ValueError("Invalid expression")

        return result

    # Biconditional
    def iff(self):
        left = self.implies()

        while self.match('<->'):
            right = self.implies()
            left = ('iff', left, right)

        return left

    # Implication
    def implies(self):
        left = self.or_expr()

        if self.match('->'):
            right = self.implies()
            return ('implies', left, right)

        return left

    # OR
    def or_expr(self):
        left = self.and_expr()

        while self.match('|'):
            right = self.and_expr()
            left = ('or', left, right)

        return left

    # AND
    def and_expr(self):
        left = self.not_expr()

        while self.match('&'):
            right = self.not_expr()
            left = ('and', left, right)

        return left

    # NOT and parentheses
    def not_expr(self):

        if self.match('!'):
            return ('not', self.not_expr())

        if self.match('('):
            result = self.iff()

            if not self.match(')'):
                raise ValueError("Missing closing parenthesis")

            return result

        if self.pos < len(self.tokens):
            token = self.tokens[self.pos]

            if re.fullmatch(r'[A-Za-z][A-Za-z0-9_]*', token):
                self.pos += 1
                return ('var', token)

        raise ValueError("Invalid expression")


# ---------------------------------------
# STEP 2: EVALUATE LOGICAL EXPRESSIONS
# ---------------------------------------

def evaluate(node, model):

    operation = node[0]

    if operation == 'var':
        return model[node[1]]

    if operation == 'not':
        return not evaluate(node[1], model)

    left = evaluate(node[1], model)
    right = evaluate(node[2], model)

    if operation == 'and':
        return left and right

    if operation == 'or':
        return left or right

    if operation == 'implies':
        return (not left) or right

    if operation == 'iff':
        return left == right


# ---------------------------------------
# STEP 3: EXTRACT VARIABLES
# ---------------------------------------

def get_variables(node):

    if node[0] == 'var':
        return {node[1]}

    if node[0] == 'not':
        return get_variables(node[1])

    return get_variables(node[1]) | get_variables(node[2])


# ---------------------------------------
# STEP 4: KNOWLEDGE BASE
# ---------------------------------------

def check_entailment(knowledge_base, query):

    kb_trees = [Parser(rule).parse() for rule in knowledge_base]
    query_tree = Parser(query).parse()

    variables = set()

    for tree in kb_trees:
        variables.update(get_variables(tree))

    variables.update(get_variables(query_tree))

    variables = sorted(variables)

    print("\nKNOWLEDGE BASE")
    print("-----------------------------")

    for rule in knowledge_base:
        print(" ", rule)

    print("\nQUERY:", query)

    print("\nTRUTH TABLE")
    print("-" * 75)

    print(" | ".join(variables) +
          " | KB | Query | Result")

    print("-" * 75)

    total_models = 0
    valid_models = 0
    counterexamples = 0

    # Generate all possible truth assignments
    for values in itertools.product([False, True],
                                    repeat=len(variables)):

        model = dict(zip(variables, values))

        total_models += 1

        # Evaluate all KB statements
        kb_result = all(
            evaluate(tree, model)
            for tree in kb_trees
        )

        # Evaluate query
        query_result = evaluate(query_tree, model)

        result = "N/A"

        if kb_result:
            valid_models += 1

            if query_result:
                result = "TRUE"
            else:
                result = "COUNTEREXAMPLE"
                counterexamples += 1

        print(" | ".join(
            str(int(model[v])) for v in variables
        ), "|",
              int(kb_result), "|",
              int(query_result), "|",
              result)

    # -----------------------------------
    # STEP 5: FINAL ENTAILMENT RESULT
    # -----------------------------------

    print("\n" + "=" * 50)
    print("FINAL RESULT")
    print("=" * 50)

    print("Total models:", total_models)
    print("Models satisfying KB:", valid_models)
    print("Counterexamples:", counterexamples)

    if valid_models == 0:
        print("Knowledge Base is INCONSISTENT")
        print("Entailment is vacuously TRUE in classical logic.")

    elif counterexamples == 0:
        print("\nQUERY IS ENTAILED BY KNOWLEDGE BASE")
        print("KB |= Query : TRUE")

    else:
        print("\nQUERY IS NOT ENTAILED BY KNOWLEDGE BASE")
        print("KB |= Query : FALSE")


# ---------------------------------------
# STEP 6: MAIN PROGRAM
# ---------------------------------------

print("KNOWLEDGE BASE USING PROPOSITIONAL LOGIC")
print("========================================")

# Facts and rules
KB = [
    "P",
    "P -> Q",
    "Q -> R"
]

# Query
query = "R"

# Check entailment
check_entailment(KB, query)
