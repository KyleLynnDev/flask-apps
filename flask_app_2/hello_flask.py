# run with: flask --app hello_flask --debug run 

from flask import Flask, render_template
from flask_bootstrap import Bootstrap5
from data import one_pot_recipes
from image_processing import get_random_negative, image_to_base64

#from flask_bootstrap import Bootstrap5

app = Flask(__name__)
bootstrap = Bootstrap5(app)

@app.route('/')
def hello():
    return  render_template('blog.html') 

# @app.route('/welcome')
# def wc():
#     s1 = 'Welcome to my page! '
#     s2 = 'Have a nice day!'
#     return s1 + s2

# in hello_flask.py
@app.route('/mytemplate')
def t_test():
   return render_template('my_template_1.html')



@app.route('/kyle')
def helloKyle():
    return render_template('index.html')

@app.route('/data')
def show_data():
    return render_template('data_display.html', 
                         recipes=one_pot_recipes)

@app.route('/random')
def random_image():
    # Get a random image and create its negative
    negative_img, selected_index = get_random_negative()
    
    if negative_img is None:
        return "Error: Could not load images", 500
    
    # Convert the negative image to base64 for embedding in HTML
    img_base64 = image_to_base64(negative_img)
    
    # Get the image names for display
    image_names = ["fish1.jpg", "fish2.jpg", "fish3.jpg"]
    selected_name = image_names[selected_index] if selected_index >= 0 else "Unknown"
    
    return render_template('random_image.html', 
                         negative_image=img_base64,
                         selected_name=selected_name,
                         selected_index=selected_index)
