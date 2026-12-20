// lancer un fil
let h = thread::spawn(move || { 1 + 1 });
// attendre sa réponse
let reponse = h.join().unwrap();
// partagé, et modifié chacun son tour
let partage = Arc::new(Mutex::new(0));
let le_mien = Arc::clone(&partage);
*le_mien.lock().unwrap() += 1;
