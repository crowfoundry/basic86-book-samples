// einen Thread starten
let h = thread::spawn(move || { 1 + 1 });
// auf seine Antwort warten
let antwort = h.join().unwrap();
// geteilt und abwechselnd geändert
let gemeinsam = Arc::new(Mutex::new(0));
let meins = Arc::clone(&gemeinsam);
*meins.lock().unwrap() += 1;
