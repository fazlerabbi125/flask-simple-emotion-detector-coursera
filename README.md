# flask-simple-emotion-detector-coursera

1. Create Flask App
```
from flask import Flask, jsonify

app = Flask(__name__)
```
2. Create endpoints:
```
from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/") # defaults to methods=['GET']
def home():
    # return "Hello, World!" # return a HTML response
    # return "<h1>Hello, World!</h1>" # return a HTML response
    # return {"message": "Hello, World!"} # return a JSON response
    return jsonify(message="Hello, World!") # return a JSON response
```
You can add variable sections to a URL by marking sections with <variable_name>. Your function then receives the <variable_name> as a keyword argument. Optionally, you can use a converter to specify the type of the argument like <converter: variable_name>.
```
from markupsafe import escape

@app.route('/user/<username>')
def show_user_profile(username):
    # show the user profile for that user
    return f'User {escape(username)}'

@app.route('/post/<int:post_id>')
def show_post(post_id):
    # show the post with the given id, the id is an integer
    return f'Post {post_id}'

@app.route('/path/<path:subpath>')
def show_subpath(subpath):
    # show the subpath after /path/
    return f'Subpath {escape(subpath)}'
```
Converter types:
| Type    | Description |
| -------- | ------- |
| string | (default) accepts any text without a slash |
| int | accepts positive integers |
| float | accepts positive floating point values |
| path | like string but also accepts slashes |
| uuid | accepts UUID strings |

To use other request methods:
```
from flask import request

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        return do_the_login()
    else:
        return show_the_login_form()
```
The request object is a [flask.Request](https://flask.palletsprojects.com/en/stable/api/#incoming-request-data) subclass
Attributes and methods include:
* **access_route**: list[str] - If a forwarded header exists this is a list of all ip addresses from the client ip to the last proxy server.
* **args**: MultiDict[str, str] - The parsed URL parameters (the part in the URL after the question mark). By default an [ImmutableMultiDict](https://werkzeug.palletsprojects.com/en/stable/datastructures/#werkzeug.datastructures.ImmutableMultiDict) is returned from this function. This can be changed by setting [parameter_storage_class](https://flask.palletsprojects.com/en/stable/api/#flask.Request.parameter_storage_class) to a different type. This might be necessary if the order of the form data is important.
* **authorization**: [Authorization](https://werkzeug.palletsprojects.com/en/stable/datastructures/#werkzeug.datastructures.Authorization) | None - The Authorization header parsed into an Authorization object. None if the header is not present.
* **cookies**: ImmutableMultiDict[str, str] - A dict with the contents of all cookies transmitted with the request.
* **files**: ImmutableMultiDict[str, FileStorage] - MultiDict object containing all uploaded files. Each key in files is the name from the `<input type="file" name="">`. Each value in files is a Werkzeug FileStorage object. It basically behaves like a standard file object you know from Python, with the difference that it also has a save() function that can store the file on the filesystem. Note that files will only contain data if the request method was POST, PUT or PATCH and the `<form>` that posted to the request had enctype="multipart/form-data". It will be empty otherwise. See the [MultiDict](https://werkzeug.palletsprojects.com/en/stable/datastructures/#werkzeug.datastructures.MultiDict) / [FileStorage](https://werkzeug.palletsprojects.com/en/stable/datastructures/#werkzeug.datastructures.FileStorage) documentation for more details about the used data structure.
* **form**: ImmutableMultiDict[str, str] -
The form parameters. By default an ImmutableMultiDict is returned from this function. This can be changed by setting parameter_storage_class to a different type. This might be necessary if the order of the form data is important.
Please keep in mind that file uploads will not end up here, but instead in the `files` attribute.
* **values**: CombinedMultiDict[str, str] - A werkzeug.datastructures.CombinedMultiDict that combines args and form.
For GET requests, only args are present, not form.
* **is_json**: bool - Check if the mimetype indicates JSON data, either application/json or application/*+json.
* **json**: Any | None - The parsed JSON data if mimetype indicates JSON (application/json)Calls get_json() with default arguments. If the request content type is not application/json, this will raise a 415 Unsupported Media Type error.
* **method** - The method the request was made with, such as GET.
* **server** - The address of the server. (host, port), (path, None) for unix sockets, or None if not known.
* **headers** - The headers received with the request.
* **url**: str - The full request URL with the [scheme](https://flask.palletsprojects.com/en/stable/api/#flask.Request.scheme), [host](https://flask.palletsprojects.com/en/stable/api/#flask.Request.host), [root path](https://flask.palletsprojects.com/en/stable/api/#flask.Request.root_path), [path](https://flask.palletsprojects.com/en/stable/api/#flask.Request.path), and [query string](https://flask.palletsprojects.com/en/stable/api/#flask.Request.query_string).
* **full_path**: str - Requested path, including the query string.
* **is_secure**: bool - True if the request was made with a secure protocol (HTTPS or WSS).
* **get_data(cache=True, as_text=False, parse_form_data=False)** - This reads the buffered incoming data from the client into a bytes object. By default this is cached but that behavior can be changed by setting cache to False.
Usually it’s a bad idea to call this method without checking the content length first as a client could send dozens of megabytes or more to cause memory problems on the server.
Note that if the form data was already parsed this method will not return anything as form data parsing does not cache the data like this method does. To implicitly invoke form data parsing function set parse_form_data to True. When this is done the return value of this method will be an empty string if the form parser handles the data. This generally is not necessary as if the whole data is cached (which is the default) the form parser will used the cached data to parse the form data. Please be generally aware of checking the content length first in any case before calling this method to avoid exhausting server memory.
If as_text is set to True the return value will be a decoded string.

Parameters:

    - cache (bool)
    - as_text (bool)
    - parse_form_data (bool)
Return type: bytes | str

* **get_json(force=False, silent=False, cache=True)** - Parse data as JSON.
If the mimetype does not indicate JSON (application/json, see is_json), or parsing fails, on_json_loading_failed() is called and its return value is used as the return value. By default this raises a 415 Unsupported Media Type resp.

Parameters:

    - force (bool) – Ignore the mimetype and always try to parse JSON.
    - silent (bool) – Silence mimetype and parsing errors, and return None instead.
    - cache (bool) – Store the parsed JSON to return for subsequent calls.
Return type:
Any | None

Some of the attributes and methods included in Flask's built-in [Response](https://flask.palletsprojects.com/en/stable/api/#response-objects) include:
* **delete_cookie(key, path='/', domain=None, secure=False, httponly=False, samesite=None, partitioned=False)** - Delete a cookie. Fails silently if key doesn’t exist.

Parameters:

    - key (str) – the key (name) of the cookie to be deleted.

    - path (str | None) – if the cookie that should be deleted was limited to a path, the path has to be defined here.

    - domain (str | None) – if the cookie that should be deleted was limited to a domain, that domain has to be defined here.

    - secure (bool) – If True, the cookie will only be available via HTTPS.

    - httponly (bool) – Disallow JavaScript access to the cookie.

    - samesite (str | None) – Limit the scope of the cookie to only be attached to requests that are “same-site”.

    - partitioned (bool) – If True, the cookie will be partitioned.

Return type: None
* **set_cookie(key, value='', max_age=None, expires=None, path='/', domain=None, secure=False, httponly=False, samesite=None, partitioned=False)** - Sets a cookie. A warning is raised if the size of the cookie header exceeds max_cookie_size, but the header will still be set.

Parameters:

    - key (str) – the key (name) of the cookie to be set.

    - value (str) – the value of the cookie.

    - max_age (timedelta | int | None) – should be a number of seconds, or None (default) if the cookie should last only as long as the client’s browser session.

    - expires (str | datetime | int | float | None) – should be a datetime object or UNIX timestamp.

    - path (str | None) – limits the cookie to a given path, per default it will span the whole domain.

    - domain (str | None) – if you want to set a cross-domain cookie. For example, domain="example.com" will set a cookie that is readable by the domain www.example.com, foo.example.com etc. Otherwise, a cookie will only be readable by the domain that set it.

    - secure (bool) – If True, the cookie will only be available via HTTPS.

    - httponly (bool) – Disallow JavaScript access to the cookie.

    - samesite (str | None) – Limit the scope of the cookie to only be attached to requests that are “same-site”.

    - partitioned (bool) – If True, the cookie will be partitioned.

Return type: None
* **status_code**: int - The HTTP status code as a number.

You can send explicitly set the status code by return the response as the first value and the status as the second value: 
```
@app.route("/")
def home():
    return ({"message": "Hello, World!"} , 200)
```

3. Use [static files](https://flask.palletsprojects.com/en/stable/quickstart/#static-files) and [render templates](https://flask.palletsprojects.com/en/stable/quickstart/#rendering-templates) if needed. For templates you can use the full power of Jinja templates. Head over to the official [Jinja Template Documentation](https://jinja.palletsprojects.com/templates/) for more information.

4. Run flask app:
```
flask --app <file used as project entry point> --debug run
```
--debug -> Debug mode. Reloads on code change <br/>
As a shortcut, if the file is named app.py or wsgi.py, you don’t have to use --app i.e. you can simply run it via `flask --debug run`. See [Command Line Interface](https://flask.palletsprojects.com/en/stable/cli/) for more details.