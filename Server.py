# from io import open
from sys import argv
import gzip, os

from flask import Flask, request, redirect, render_template, make_response

flaskApp = Flask(__name__, template_folder="App")

@flaskApp.route("/App")
def FetchIndexPage():
	return open("App/Index.html").read()

@flaskApp.route("/")
def RedirectToIndexPage():
	return redirect("/App", 200)

@flaskApp.get("/Static/<path:link>")
def FetchStaticContent(link):
	if (request.headers["Accept"].find("text/css") != -1):
		response = make_response(open("App/Static/" + link).read())
		response.content_type = "text/css"
		return response
	elif (str(link).endswith(".ttf")):
		response = make_response(open("App/Static/" + link, 'r+b'))
		response.content_type = "font/ttf"
		return response
	elif (str(link).endswith(".js")):
		response = make_response(open("App/Static/" + link).read())
		response.content_type = "text/javascript"
		return response

	response = make_response("<h1>Resource not found (404)</h1>", 404)
	return response

# @flaskApp.route("/Board", methods = ["GET", "POST"])
# def BoardFunction():
# 	if request.method == "POST":
# 		data = request.json
# 		for item in data:
# 			fields[item] = data[item]

# 		return "{\"Status\": 201}", 201
# 	elif request.method == "GET":
# 		return 

if __name__ == "__main__":

	flaskApp.run(debug=False if "--public" in argv else True, host="0.0.0.0")