from fastapi import FastAPI, HTTPException
from supabase import create_client, Client
from dotenv import load_dotenv
import os


load_dotenv()


app = FastAPI(
    title="TradeMate Inventory API",
    description="FastAPI CRUD example connected to Supabase",
    version="1.0.0"
)


SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    raise Exception("Supabase credentials missing. Check your .env file.")

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

@app.post("/create_item")
def create_item(name: str, price: float, quantity: int):
    data = {"name": name, "price": price, "quantity": quantity}
    res = supabase.table("inventory").insert(data).execute()
    if res.data:
        return {"message": "Item created successfully", "data": res.data}
    raise HTTPException(status_code=400, detail="Insert failed")



@app.get("/items")
def get_items():
    res = supabase.table("inventory").select("*").execute()
    return {"count": len(res.data), "items": res.data}



@app.get("/get_item/{item_id}")
def get_item(item_id: int):
    res = supabase.table("inventory").select("*").eq("id", item_id).execute()
    if res.data:
        return res.data[0]
    raise HTTPException(status_code=404, detail="Item not found")



@app.put("/update_item/{item_id}")
def update_item(item_id: int, name: str = None, price: float = None, quantity: int = None):
    update_data = {}
    if name:
        update_data["name"] = name
    if price:
        update_data["price"] = price
    if quantity is not None:
        update_data["quantity"] = quantity

    if not update_data:
        raise HTTPException(status_code=400, detail="No update fields provided")

    res = supabase.table("inventory").update(update_data).eq("id", item_id).execute()
    if res.data:
        return {"message": "Item updated successfully", "data": res.data}
    raise HTTPException(status_code=404, detail="Item not found or update failed")



@app.delete("/delete_item/{item_id}")
def delete_item(item_id: int):
    res = supabase.table("inventory").delete().eq("id", item_id).execute()
    if res.data:
        return {"message": "Item deleted successfully", "data": res.data}
    raise HTTPException(status_code=404, detail="Item not found")
