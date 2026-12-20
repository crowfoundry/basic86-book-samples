// fa partire un thread
let h = thread::spawn(move || { 1 + 1 });
// aspetta la sua risposta
let risposta = h.join().unwrap();
// condiviso, e cambiato a turno
let condiviso = Arc::new(Mutex::new(0));
let mio = Arc::clone(&condiviso);
*mio.lock().unwrap() += 1;
