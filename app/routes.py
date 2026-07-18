from app import app
from flask import render_template, flash, redirect #the init probably has import jinja
from app.forms import LoginForm, AddForm
import main

#to implement username by the login passed
@app.route('/')
@app.route('/index')
def index():
    user = {'username': 'Giammarco'}
    tasks = {
        'to_do': ['Wash the car', 'Clean the house', 'Cook dinner'],
        'in_progress': ['Taking a nap'],
        'done': ['Sing a song']
    }
    return render_template('index.html', title='Home',user = user, tasks=tasks)

@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if(form.validate_on_submit()):
        flash('Login requested for user {}, remember_me={}'.format(
            form.username.data, form.remember_me.data))
        return redirect('/index')
    return render_template('login.html', title='Sign in', form = form)

@app.route('/add', methods=['GET', 'POST'])
def add():
    form = AddForm()
    if(form.validate_on_submit()):
        flash(("Task:[ {} ] added!").format(form.task.data))
        main.add_task(str(form.task.data))
        return redirect('/index')
    return render_template('add.html', title='Add Task', form = form)

@app.route('/list_to_do')
def list_todo():
    list = main.list_todo()
    return render_template('list_to_do.html', list=list, title='To Do List')

@app.route('/list_in_progress')
def list_in_progress():
    list = main.list_in_progress()
    return render_template('list_in_progress.html', list=list, title='In progress List')

@app.route('/list_done')
def list_done():
    list = main.list_done()
    return render_template('list_done.html', list=list, title='Done List')



