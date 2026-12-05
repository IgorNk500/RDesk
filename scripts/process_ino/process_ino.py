"""Prototypes and header generator for .ino files"""
import re
import os
from os import path

COMMENT_WARNING = "/*\n * WARNING! AUTO GENERATED FILE!\n * DONT CHANGE IT, USE 'python ino2cpp.py' INSTEAD!\n */"
COMMENT_INCLUDE = "// Include auto-generated header with function prototypes"

IFNDEF_HEADER  = "#ifndef {}"
DEFINE_HEADER  = "#define {}"
ENDIF_HEADER   = "#endif // {}"
INCLUDE_HEADER = '#include "{}"'
PRAGMA_REGION_FUNCTIONS = "#pragma region Function prototypes"
PRAGMA_ENDREGION        = "#pragma endregion"

INCLUDE_ARDUINO = "#include <Arduino.h>"
INCLUDE_LOCAL   = '#include "{}"'
INCLUDE_GLOBAL  = '#include <{}>'

# Function definitions pattern
PATTERN = re.compile(r'^\s*([a-zA-Z_][\w\s\*&:<>]*?)\s+([a-zA-Z_]\w*)\s*\(([^;{}]*?)\)\s*\{',
                     re.MULTILINE
                    )

def gen_header_define_name(input_file: str):
    return "_" + input_file.replace(".", "_").upper()


def process_ino(input_file: str, output_file: str, output_header: str, 
                local_includes: list[str] = [], global_includes: list[str] = [],
                encoding: str = "utf-8"):
    with open(path.normpath(input_file), "r", encoding=encoding) as f:
        content = f.read()

    functions = PATTERN.findall(content)

    prototypes = []
    for ret_type, name, args in functions:
        # Skip setup() and loop()
        if name == "setup" or name == "loop":
            continue

        # Prepare arguments
        args = ', '.join(arg.strip() for arg in args.split(',') if arg.strip())

        # Generate prototype
        prototypes.append(
            f"{ret_type.strip()} {name}({args});"
        )

    # Generate header (.hpp) file
    with open(path.normpath(output_header), "w", encoding=encoding) as f:
        # Write header content
        f.write(COMMENT_WARNING + '\n')

        hd_name = gen_header_define_name(path.basename(input_file))
        f.write(IFNDEF_HEADER.format(hd_name) + '\n')
        f.write(DEFINE_HEADER.format(hd_name) + '\n')
        f.write(INCLUDE_ARDUINO + '\n')
        if local_includes or global_includes: f.write('\n')

        if local_includes:
            for include in local_includes:
                f.write(INCLUDE_LOCAL.format(include) + '\n')

        if global_includes:
            for include in global_includes:
                f.write(INCLUDE_GLOBAL.format(include) + '\n')

        f.write('\n\n')
        f.write(PRAGMA_REGION_FUNCTIONS  + '\n')
        f.write('\n')
        f.write('\n'.join(prototypes) + '\n')
        f.write('\n')
        f.write(PRAGMA_ENDREGION  + '\n')
        f.write('\n\n')
        f.write(ENDIF_HEADER.format(hd_name) + '\n')
        f.write('\n')

    # Check already generated file
    if path.exists(output_file) and path.isfile(output_file):
        print(f"process_ino.py: I: {output_file} exists, trying to merge...")
        #merge = True
        with open(path.normpath(output_file), "r", encoding=encoding) as f:
            output_content = f.read()
    else:
        #merge = False
        output_content = content

    # Generate source (.cpp) file
    with open(path.normpath(output_file), "w", encoding=encoding) as f:
        #f.write(COMMENT_WARNING)

        include_header = INCLUDE_HEADER.format(path.basename(output_header))
        if not include_header in output_content:
            f.write(COMMENT_INCLUDE + '\n')
            f.write(include_header + '\n')
            f.write('\n')
            
        f.write(output_content)
        f.write('\n')

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__, prog=globals().get("__prog__", None))

    parser.add_argument("INPUT", type=str,
                        help="path to .ino input file")
    parser.add_argument("-o", "--output", type=str, required=False, default="",
                        help="path to output file. DEFAULT: INPUT + .cpp")
    parser.add_argument("-H", "--header", type=str, required=False, default="",
                        help="path to output header file. DEFAULT: INPUT + .hpp")
    parser.add_argument("-i", "--include", type=str, action="append", default=[],
                        help='additional local("") include for the header')
    parser.add_argument("-I", type=str, action="append", default=[],
                        help="additional global(<>) include for the header")
    parser.add_argument("-e", "--encoding", type=str, required=False, default="utf-8",
                        help="input & output files encoding. DEFAULT: utf-8")
    args = parser.parse_args()

    input_file    = args.INPUT
    output_file   = args.output if args.output else input_file + ".cpp"
    output_header = args.header if args.header else input_file + ".hpp"

    try:
        process_ino(input_file, output_file, output_header,
                    local_includes=args.include, global_includes=args.I,
                    encoding=args.encoding)
    except Exception as e:
        print("process_ino.py: E:", str(e))
        raise e
