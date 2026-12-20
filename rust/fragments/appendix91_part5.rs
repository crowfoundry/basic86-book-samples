impl Bowl {
    fn new() -> Bowl { ... }        // Bowl::new()
    fn is_full(&self) -> bool { ... } // bowl.is_full()
    fn add(&mut self, n: u32) { ... } // bowl.add(3)
}
enum Light { Red, Yellow, Green }   // Light::Red
match x { Some(v) => ..., None => ... }
match text.parse::<i32>() { Ok(n) => ..., Err(e) => ... }
if let Some(v) = maybe { ... }
