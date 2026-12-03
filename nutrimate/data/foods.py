# name, slot, kcal, protein, carbs, fat, diet(veg/vegan/nonveg), allergens
_RAW = [
 ("Oats with banana & almonds","breakfast",340,11,52,9,"veg","nuts,gluten"),
 ("Vegetable poha with peanuts","breakfast",310,8,50,9,"vegan","nuts"),
 ("Idli (3) with sambar","breakfast",290,10,54,3,"vegan",""),
 ("Masala omelette (3 eggs) + toast","breakfast",420,24,22,26,"nonveg","eggs,gluten"),
 ("Greek yogurt, berries & seeds","breakfast",260,18,28,8,"veg","dairy"),
 ("Moong dal chilla (3) with chutney","breakfast",300,17,40,6,"vegan",""),
 ("Tofu scramble with toast","breakfast",330,22,30,13,"vegan","soy,gluten"),
 ("Grilled chicken, brown rice & veggies","lunch",520,42,55,12,"nonveg",""),
 ("Dal tadka, 2 roti & salad","lunch",480,19,76,10,"vegan","gluten"),
 ("Paneer bhurji wrap with salad","lunch",510,27,48,22,"veg","dairy,gluten"),
 ("Rajma chawal bowl","lunch",500,18,86,8,"vegan",""),
 ("Fish curry with steamed rice","lunch",530,35,60,16,"nonveg","fish"),
 ("Chickpea quinoa power bowl","lunch",470,20,68,12,"vegan",""),
 ("Egg curry with 2 roti","lunch",500,26,52,20,"nonveg","eggs,gluten"),
 ("Grilled paneer tikka with veggies","dinner",430,28,16,28,"veg","dairy"),
 ("Chicken stir-fry with vegetables","dinner",410,38,22,18,"nonveg","soy"),
 ("Palak dal with 1 roti","dinner",380,18,52,9,"vegan","gluten"),
 ("Baked salmon with sweet potato","dinner",520,36,38,24,"nonveg","fish"),
 ("Mixed veg khichdi with curd","dinner",400,15,66,8,"veg","dairy"),
 ("Tofu & broccoli stir-fry with rice","dinner",420,24,48,14,"vegan","soy"),
 ("Egg bhurji with multigrain roti","dinner",400,25,34,17,"nonveg","eggs,gluten"),
 ("Apple with peanut butter","snack",200,6,26,9,"vegan","nuts"),
 ("Roasted chana (50 g)","snack",180,10,28,3,"vegan",""),
 ("Whey protein shake with milk","snack",230,28,14,6,"veg","dairy"),
 ("Boiled eggs (2) with pepper","snack",150,12,1,10,"nonveg","eggs"),
 ("Fruit bowl with chia seeds","snack",160,3,34,3,"vegan",""),
 ("Buttermilk & almonds","snack",170,8,10,11,"veg","dairy,nuts"),
]
FOODS = [dict(name=a, slot=b, kcal=c, p=d, c=e, f=f, diet=g, al=[x for x in h.split(",") if x])
         for a, b, c, d, e, f, g, h in _RAW]
SPLIT = {"breakfast": .25, "lunch": .35, "dinner": .30, "snack": .10}
