from flask import Flask,request,jsonify
from database import init_db,create_table,add_item
from rabbitmq_producer import send_to_queue
from celery_app import process_item
import time 
import threading
import requests




app=Flask(__name__)
init_db()
create_table()
@app.route('/items',methods=['POST'])
def create_item():
    
    data=request.get_json()
    if  not data and 'item' not in data:
        return jsonify({"error":"missing item or invalid json"}),400
    item_name=data["item"]
    
    if not item_name or str(item_name).strip()=="":
        return jsonify({"error":'item value cannot be empty'}),400
    item_name=str(item_name).strip()
    
    item_id=add_item(item_name)
    if item_id is None:
        return jsonify({"error":"somethnf went wrong while saving to the db "}),500
    payload={
        "id":item_id,
        "item":item_name
    }
    sent=send_to_queue(payload)
   
    if not sent:
         return jsonify({"error":"item saved but not send to queue"}),500
    return jsonify({"message":"item saved"}),202
    
def get_url(delay_value):
    url=f"https://httpbin.org/delay/{delay_value}"
    response=requests.get(url)
    return response

@app.route('/concurrent',methods=['GET'])
def concurrent():
    delay_value=request.args.get('delay_value')
    if not delay_value :
        return jsonify({"error":"missing the delay value"}),400
    delay_value=int(delay_value)
    start_time=time.time()
    threads=[]
    for i in range(5):
        thread=threading.Thread(target=get_url,args=(delay_value,))
        threads.append(thread)
        thread.start()
    for thread in threads:
            
        thread.join()
    end_time=time.time()
    time_taken=round(end_time-start_time,2)
    return jsonify({"Time_token":time_taken})  ,200
  
        
    

        
if __name__=='__main__':
    app.run(debug=True , use_reloader=False)    