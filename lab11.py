# Intermediate programming practice: async and sockets.
#
# For EACH problem, work out your problem-solving OUTLINE first, then implement it (you
# may use an AI assistant to help - see the README). The async parts must actually run
# their work CONCURRENTLY (that's the whole point), not one after another.
#
# Do not rename the functions - the tests use these names.

import asyncio
import socket


async def gather_doubled(numbers):
    # Outline (write your plan here first):
    # Needs to run each task at the same time. Need a loop that runs for each element
    # in the list, each loop is an co-routine that will be passed to gather
    # first store my co-routines, then run all with .gather() 
    coroutines = []
    for number in numbers:
        async def coroutine(n):
            return n * 2
        
        task = coroutine(number)
        coroutines.append(task)

    return await asyncio.gather(*coroutines)


async def fastest(jobs):
    # Outline: Similar to previous problem. Need to run these async but only return 
    # the one that finishes first, which should be "b". Store all coroutines and factor in the delay,
    # then loop through all coroutines, and whichever coroutine is first in .as_completed will end this
    # function and only return the first element, the one that finished first.

    coroutines = []
    for job in jobs:
        async def coroutine(job):
            await asyncio.sleep(job[1])
            return job[0]
            
        task = coroutine(job)
        coroutines.append(task)

    for completed in asyncio.as_completed(coroutines):
        result = await completed
        return result



def echo_once(host, port, message):
    # Outline: encode message to bytes with .encode()
    # send to server, then use .recv to get it back

    encoded_message = message.encode()

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((host, port))
        s.sendall(encoded_message)
        decoded_message = s.recv(1024).decode()
        return decoded_message




def main():
    # Optional scratch space - try the async parts here, e.g.:
    print(asyncio.run(fastest([("A", 0.06), ("B", 0.02), ("C", 0.04)])))
    pass


if __name__ == "__main__":
    main()