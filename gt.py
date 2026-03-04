from telethon import TelegramClient, functions, types
from telethon.errors import RPCError
from telethon.tl.types import InputPeerSelf, InputPeerChannel, InputPeerUser, InputPeerChat
from telethon.tl.functions.payments import GetPaymentFormRequest, SendStarsFormRequest

import telethon
from telethon import TelegramClient


api_id = 0
api_hash = ''
client = TelegramClient('main', api_id, api_hash)

async def main():
    

    
    
    user = await client.get_input_entity(0) #put receiver id
    
    try:
        invoice = types.InputInvoiceStarGift(
            peer=user,
            gift_id=5922558454332916696,
            hide_name=False,
            include_upgrade=None,
            message=types.TextWithEntities(text="gift description", entities=[])
        )
        form = await client(GetPaymentFormRequest(invoice=invoice))
        await client(SendStarsFormRequest(form_id=form.form_id, invoice=invoice))

    except Exception as e:
        print(e)


    
    

    
with client:
    client.loop.run_until_complete(main())
