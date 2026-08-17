# ============================================
# MODULE: MODELS (Car & User classes)
# ============================================

import hashlib

class Car:
    def __init__(self, car_id, brand, model, category, price_per_day, available="Available"):
        self.car_id = car_id
        self.brand = brand
        self.model = model
        self.category = category
        self.price_per_day = float(price_per_day) if price_per_day is not None else 0.0
        self.available = available if available is not None else "Available"

    def to_dict(self):
        return {
            "car_id": self.car_id, 
            "brand": self.brand, 
            "model": self.model,
            "category": self.category, 
            "price_per_day": self.price_per_day,
            "available": self.available
        }

    @classmethod
    def from_dict(cls, data):
        car_id = data.get("car_id") or data.get("Car ID")
        try:
            car_id = int(car_id)
        except Exception:
            car_id = 0

        brand = data.get("brand") or data.get("Brand") or ""
        model = data.get("model") or data.get("Model") or ""
        category = data.get("category") or data.get("Category") or ""

        price_val = data.get("price_per_day") or data.get("Price Per Day") or 0.0
        try:
            if isinstance(price_val, str):
                cleaned = price_val.replace("Rs.", "").replace("rs.", "").replace("₹", "").replace(",", "").strip()
                price = float(cleaned)
            else:
                price = float(price_val)
        except Exception:
            price = 0.0

        available = data.get("available") or data.get("Available") or "Available"
        return cls(car_id, brand, model, category, price, available)


class User:
    def __init__(self, username, password_hash, role="Customer"):
        self.username = username
        self.password_hash = password_hash
        self.role = role

    def to_dict(self):
        return {
            "username": self.username,
            "password_hash": self.password_hash,
            "role": self.role
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            username=data.get("username", ""),
            password_hash=data.get("password_hash", ""),
            role=data.get("role", "Customer")
        )

    @staticmethod
    def hash_password(password):
        return hashlib.sha256(password.encode()).hexdigest()