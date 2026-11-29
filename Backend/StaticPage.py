from Backend.FlaskApp import flaskApp
from flask import request, redirect, make_response

@flaskApp.route("/")
def RedirectToIndexPage():
	return redirect("/App", 200)

@flaskApp.route("/App")
def GetIndexPage():
	return open("App/Index.html").read()

@flaskApp.route("/Battleboard.html")
def FetchFile():
	return open("App/Battleboard.html").read()

@flaskApp.get("/favicon.ico")
def GetFavicon():
	return "{\"Status\": 404}", 404

@flaskApp.get("/Static/<path:link>")
def GetStaticContent(link):
	try:
		if (str(link).endswith(".ttf")):
			response = make_response(open("App/Static/" + link, 'r+b'))
			response.content_type = "font/ttf"
			return response
		elif (str(link).endswith(".otf")):
			response = make_response(open("App/Static/" + link, 'r+b'))
			response.content_type = "font/otf"
			return response
		elif (str(link).endswith(".webp") or str(link).endswith(".png") or str(link).endswith(".jpg")):
			response = make_response(open("App/Static/" + link, 'r+b').read())
			response.content_type = "image/*"
			return response

		response = make_response(open("App/Static/" + link).read())
		if (request.headers["Accept"].find("text/css") != -1):
			response.content_type = "text/css"
		elif (str(link).endswith(".js")):
			response.content_type = "text/"
	except:
		return "{\"Status\": 404}", 404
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
