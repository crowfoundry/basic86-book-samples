// palaiž pavedienu
let h = thread::spawn(move || { 1 + 1 });
// gaida tā atbildi
let atbilde = h.join().unwrap();
// kopīga vērtība, ko maina pēc kārtas
let kopigs = Arc::new(Mutex::new(0));
let mans = Arc::clone(&kopigs);
*mans.lock().unwrap() += 1;
