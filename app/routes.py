from app import app
from flask import render_template, flash, redirect #the init probably has import jinja
from app.forms import LoginForm, AddDeleteForm
import main

#to implement username by the login passed
@app.route('/')
@app.route('/index')
def index():
    user = {'username': 'Giammarco'}
    return render_template('index.html', title='Home',user = user)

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
    form = AddDeleteForm()
    if(form.validate_on_submit()):
        main.add_task(str(form.task.data))
        flash(("Task:[ {} ] added!").format(form.task.data))
        return redirect('/index')
    return render_template('add.html', title='Add Task', form = form)

@app.route('/delete', methods=['GET', 'POST'])
def delete():
    form = AddDeleteForm()
    if(form.validate_on_submit()):
        main.delete_task(str(form.task.data))
        flash(("Task: [ {} ] deleted!").format(form.task.data))
        return redirect('/index')
    return render_template('delete.html', title='Delete Task', form = form)

@app.route('/list_to_do')
def list_todo():
    list = main.list_todo()
    if len(list)>0:
        return render_template('list_to_do.html', list=list, title='To Do List')
    else:
        flash('To do tasks not found!')
        return redirect('/index')

@app.route('/list_in_progress')
def list_in_progress():
    list = main.list_in_progress()
    if len(list)>0:
        return render_template('list_in_progress.html', list=list, title='In progress List')
    else:
        flash('In progress tasks not found!')
        return redirect('/index')

@app.route('/list_done')
def list_done():
    list = main.list_done()
    if len(list)>0:
        return render_template('list_done.html', list=list, title='Done List')
    else:
        flash('Done tasks not found!')
        return redirect('/index')



