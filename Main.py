import Backend.Server
from sys import argv

Backend.Server.Run(False if "--public" in argv else True)