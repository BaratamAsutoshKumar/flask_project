import numpy as np 
from flask import Flask, request, render_template

from PIL import Image 

import io


app= Flask(__name__) 
