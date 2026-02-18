import json
from aiohttp import web
from . import artist_data


def register(server):
    @server.PromptServer.instance.routes.get("/anima/artists")
    async def get_artists(_req):
        return web.Response(
            content_type="application/json",
            text=json.dumps(artist_data.load()),
        )

    @server.PromptServer.instance.routes.get("/anima/random")
    async def get_random(_req):
        artist = artist_data.pick_random()
        if not artist:
            return web.Response(status=404)
        return web.Response(
            content_type="application/json",
            text=json.dumps(artist),
        )
