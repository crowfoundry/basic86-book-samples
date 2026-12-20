// poner un hilo en marcha
let h = thread::spawn(move || { 1 + 1 });
// esperar su respuesta
let respuesta = h.join().unwrap();
// compartido, y cambiado por turnos
let compartido = Arc::new(Mutex::new(0));
let mio = Arc::clone(&compartido);
*mio.lock().unwrap() += 1;
