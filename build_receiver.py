from receiver.main import app, settings
import uvicorn
if __name__ == '__main__':
    print('VISION LINK RECEPTOR listo')
    uvicorn.run(app, host=settings['host'], port=settings['port'])
