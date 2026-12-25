"""#2173: a row whose test name is defined in several files runs only those files. One area file,
a literal list. Each row names a test in tests/test_mutation_test_nodeid.py that must go red when
the narrowing is undone: back to the whole `tests/` directory, a name listed twice, or methods in
a class invisible again."""

H = "scripts/mutate_behaviour_suite.py"

MUTATIONS = [
    ("#2173: a name defined in several files collects the whole tests/ directory again",
     H,
     '    if paths:\n        return [*paths, "-k", base]',
     '    if len(paths) == 1:\n        return [*paths, "-k", base]',
     "test_a_name_defined_in_several_files_is_narrowed_to_exactly_those_files"),
    ("#2173: a name defined twice in one file is listed twice",
     H,
     '                if rel_f not in files:\n                    files.append(rel_f)',
     '                files.append(rel_f)',
     "test_a_name_defined_twice_in_one_file_is_listed_once"),
    ("#2173: a test method inside a class is invisible to the name map again",
     H,
     'for name in re.findall(r"^\\s*(?:async\\s+)?def (test_\\w+)\\(", body, re.M):',
     'for name in re.findall(r"^def (test_\\w+)\\(", body, re.M):',
     "test_a_test_method_inside_a_class_is_narrowed_to_its_file"),
]
