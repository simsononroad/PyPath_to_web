from jinja2 import Environment, FileSystemLoader
import os

def var():
    while True:
        dir_path = str(input("Enter the path to the main python file (str)\n>>>"))
        web_path = str(input("Path on website (str)\n>>>"))

        is_render = input("render template (Bool)\n>>>")
        if is_render.lower() != "true" or is_render.lower() != "false":
            print("\n\tIs render need to be a bool\n")
            continue
        
        is_render = bool(is_render)
        print(is_render)
        
        redirect_url = ""
        methods = []
        render_html_name = ""
        if is_render == False:
            redirect_url = input("Give the redirect function name (str)\n>>>")
            methods = input("Give the methods (list) ( ['POST'] )\n>>>")
        elif is_render:
            render_html_name = input("give the html file name")
        return dir_path, web_path, is_render, redirect_url, methods, render_html_name


def remove_line_by_content(filename, line_to_remove):
    with open(filename, 'r') as file:
        lines = file.readlines()
    
    with open(filename, 'w') as file:
        for line in lines:
            # Strip newline for accurate comparison
            if line.strip('\n') != line_to_remove:
                file.write(line)
   

def read_file(dir_path="flask_t", py_path="flask_t/app.py",web_path="/test", render_html="test.html"):
    env = Environment(loader=FileSystemLoader("flask/temps/"))
    ret_temp = env.get_template("return.jinja")
    ret_cont = ret_temp.render(web_path=web_path, fun_name=web_path[1:], render_name=render_html)
    path = f"{dir_path}/templates/{render_html}"
    if not os.path.isfile(path):
        os.mknod(path)
    
    remove_line_by_content(py_path, 'if __name__ == "__main__":')
    remove_line_by_content(py_path, '    app.run(debug=True)')
    
    with open(py_path, "a") as f:
        f.write(ret_cont)
    
if __name__ == "__main__":
    read_file()