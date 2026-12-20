// start a thread
let h = thread::spawn(move || { 1 + 1 });
// wait for its answer
let answer = h.join().unwrap();
// shared, and changed in turns
let shared = Arc::new(Mutex::new(0));
let mine = Arc::clone(&shared);
*mine.lock().unwrap() += 1;
