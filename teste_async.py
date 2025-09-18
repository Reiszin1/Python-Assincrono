# chapar pão
# fritar hamburguer
# montar sanduiche
# fazer milkshake

from time import sleep
import asyncio


# SINCRONO
class SyncSpongeBob:
    def cook_bread(self):
        sleep(3)

    def cook_hamburger(self):
        sleep(10)

    def mount_sandwich(self):
        sleep(3)

    def make_milkshake(self):
        sleep(5)

    def cook(self):
        self.cook_bread()
        self.cook_hamburger()
        self.mount_sandwich()
        self.make_milkshake()

# sync_spongebob = SyncSpongeBob()

# sync_spongebob.cook()

# ASSINCRONO
class asSyncSpongeBob:
    async def cook_bread(self):
        await asyncio.sleep(3)

    async def cook_hamburger(self):
        await asyncio.sleep(10)

    async def mount_sandwich(self):
        await asyncio.sleep(3)

    async def make_milkshake(self):
        await asyncio.sleep(5)

    async def cook(self):
        await asyncio.gather(
            self.cook_bread(),
            self.cook_hamburger(),
            self.make_milkshake()
        )

        await self.mount_sandwich()

assync_spongebob = asSyncSpongeBob()

asyncio.run(assync_spongebob.cook())