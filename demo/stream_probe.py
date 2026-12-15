"""Native vLLM input-stream probe; requires GPU and streaming-capable vLLM.
Separate from browser demo: do not claim browser uses persistent KV.
"""
import argparse, asyncio, time

async def run(a):
    from vllm import SamplingParams
    from vllm.engine.arg_utils import AsyncEngineArgs
    from vllm.inputs.data import StreamingInput
    from vllm.sampling_params import RequestOutputKind
    from vllm.v1.engine.async_llm import AsyncLLM
    from transformers import AutoTokenizer
    tok=AutoTokenizer.from_pretrained(a.model)
    engine=AsyncLLM.from_engine_args(AsyncEngineArgs(model=a.model,max_model_len=2048))
    params=SamplingParams(temperature=0,max_tokens=a.chunk,output_kind=RequestOutputKind.DELTA)
    started=time.perf_counter()
    async def chunks():
        first=tok.apply_chat_template([{'role':'user','content':'Count slowly from one to one hundred, separating each number with a comma.'}],tokenize=True,add_generation_prompt=True)
        yield StreamingInput(prompt={'prompt_token_ids':first})
        await asyncio.sleep(a.delay)
        print(f'\n[INPUT at {time.perf_counter()-started:.3f}s] New observation',flush=True)
        yield StreamingInput(prompt={'prompt_token_ids':tok.encode('\n[New user instruction: stop counting and say HELLO.]\n',add_special_tokens=False)})
    try:
        async for out in engine.generate(prompt=chunks(),sampling_params=params,request_id='duplex-probe'):
            for completion in out.outputs: print(f'[{time.perf_counter()-started:.3f}s] {completion.token_ids!r} {completion.text!r}',flush=True)
    finally: engine.shutdown()

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--model',default='Qwen/Qwen3-4B-Instruct-2507');p.add_argument('--chunk',type=int,default=64);p.add_argument('--delay',type=float,default=.2);asyncio.run(run(p.parse_args()))
