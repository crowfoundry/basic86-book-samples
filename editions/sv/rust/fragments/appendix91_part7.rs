// starta en tråd
let h = thread::spawn(move || { 1 + 1 });
// vänta på dess svar
let svar = h.join().unwrap();
// delad, och ändras i tur och ordning
let delad = Arc::new(Mutex::new(0));
let mitt = Arc::clone(&delad);
*mitt.lock().unwrap() += 1;
