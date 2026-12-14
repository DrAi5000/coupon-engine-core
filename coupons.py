def apply_coupon(subtotal: float, percent: float) -> float:
  if percent <= 0 or percent > 50:
    raise ValueError("Discount percent must be between 1 and 50")
  discount = round(subtotal * (percent / 100), 2)
  discount = min(discount, 100.00)
  return round(subtotal - discount, 2)
